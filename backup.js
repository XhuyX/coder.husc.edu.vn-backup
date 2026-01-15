/**
 * DEEP ARCHIVE V3 - Tool backup code cho coder.husc.edu.vn
 * Author: Huỳnh Huy (Architected by Gemini)
 */

const axios = require('axios');
const cheerio = require('cheerio');
const fs = require('fs-extra');
const pLimit = require('p-limit');

// --- CẤU HÌNH (Dán Cookie mới của bạn vào đây) ---
const MY_COOKIE = 'csrftoken=YdiSrGN3Sz37MTuR1i3P5pbkaTMHY3GY4fRSxjWXOY5YJSR8FJR7Gn2tDPuXjASR; sessionid=7vqaawlngirox9rxoo21fgab25gnblal';

const USERNAME = 'Kuro_Neko';
const BASE_URL = 'https://coder.husc.edu.vn';
const USER_AGENT = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36 Edg/143.0.0.0';
const CONCURRENCY_LIMIT = 5; 
// ----------------

const limit = pLimit(CONCURRENCY_LIMIT);

const client = axios.create({
    baseURL: BASE_URL,
    headers: {
        'Cookie': MY_COOKIE,
        'User-Agent': USER_AGENT,
        'Referer': `${BASE_URL}/submissions/user/${USERNAME}/`,
    },
    timeout: 15000
});

// Map đuôi file
const getExtension = (lang) => {
    if (!lang) return '.txt';
    lang = lang.toLowerCase();
    if (lang.includes('c++') || lang.includes('cpp')) return '.cpp';
    if (lang.includes('py')) return '.py';
    if (lang.includes('java')) return '.java';
    if (lang.includes('pas')) return '.pas';
    return '.txt';
};

async function getSubmissions(page) {
    try {
        // Lọc sẵn status=AC ngay từ URL để đỡ tốn công
        const url = `/submissions/user/${USERNAME}/?status=AC&page=${page}`;
        console.log(` Đang quét danh sách bài AC trang ${page}...`);
        
        const { data } = await client.get(url);
        const $ = cheerio.load(data);
        
        // Kiểm tra Login
        if ($('form[action="/accounts/login/"]').length > 0) {
            console.error(" LỖI: Cookie hết hạn! Vui lòng lấy cookie mới.");
            process.exit(1);
        }

        const submissions = [];
        
        // Tìm các thẻ chứa link bài nộp theo cấu trúc bạn cung cấp
        // <div class="sub-prop"> ... <a href="/submission/712319">
        $('.sub-prop').each((i, el) => {
            const linkTag = $(el).find('a[href^="/submission/"]');
            if (linkTag.length > 0) {
                const subLink = linkTag.attr('href'); // /submission/712319
                const id = subLink.split('/').pop();
                
                // Ở trang danh sách này hơi khó lấy tên bài chính xác vì nó nằm ở cột khác
                // Ta sẽ tạm đặt tên là Submission_ID, hoặc lấy tên bài trong hàm download sau
                submissions.push(id);
            }
        });

        return submissions; // Trả về danh sách ID
    } catch (error) {
        if (error.response && error.response.status === 404) return [];
        console.error(` Lỗi quét trang ${page}:`, error.message);
        return [];
    }
}

async function downloadSourceCode(id) {
    const fileNamePrefix = `Submission_${id}`;
    // Kiểm tra sơ bộ xem file đã tồn tại chưa (bỏ qua đuôi file)
    const existingFile = fs.readdirSync('./solutions').find(f => f.includes(id));
    if (existingFile) {
        console.log(` Đã tồn tại: ${existingFile}`);
        return;
    }

    try {
        // Vào trang xem code (src)
        const { data } = await client.get(`/src/${id}`);
        const $ = cheerio.load(data);

        // 1. Lấy Code từ thẻ td.source-code (như bạn cung cấp)
        // .text() sẽ tự động bỏ các thẻ HTML và lấy nội dung code thuần
        let code = $('td.source-code').text();

        // 2. Lấy Ngôn ngữ từ thẻ .submission-date (như bạn cung cấp)
        // Cấu trúc: <span class="submission-date"> ... <br> <span>Python 3</span> </span>
        // Ta lấy cái span cuối cùng bên trong .submission-date
        let lang = $('.submission-date span').last().text().trim();

        // 3. Lấy tên bài (để đặt tên file cho đẹp)
        // Thường tên bài nằm ở tiêu đề hoặc breadcrumb. Nếu không tìm thấy thì dùng ID.
        let problemName = $('h2').first().text().trim() || 
                          $('.content-description-left h3').text().trim() || 
                          'Unknown_Problem';
        
        // Làm sạch tên file
        const safeName = problemName.replace(/[^a-z0-9\s_-]/gi, '').trim().replace(/\s+/g, '_');
        const ext = getExtension(lang);
        const fileName = `${safeName}_${id}${ext}`;
        const filePath = `./solutions/${fileName}`;

        // Header đẹp
        const fileContent = `/**\n * Problem: ${problemName}\n * Submission ID: ${id}\n * Language: ${lang}\n * User: ${USERNAME}\n */\n\n${code}`;

        await fs.outputFile(filePath, fileContent);
        console.log(` Đã tải: ${fileName} (${lang})`);

    } catch (error) {
        console.error(` Lỗi tải bài ${id}:`, error.message);
    }
}

async function main() {
    console.log(" Bắt đầu chiến dịch Deep Archive (Coder HUSC Mode)...");
    await fs.ensureDir('./solutions');

    let page = 1;
    let hasMore = true;

    while (hasMore) {
        const submissionIds = await getSubmissions(page);
        
        if (submissionIds.length === 0) {
            console.log(" Không tìm thấy bài nào nữa. Kết thúc.");
            break;
        }

        console.log(`   -> Tìm thấy ${submissionIds.length} bài AC. Bắt đầu tải...`);

        // Tải song song
        const tasks = submissionIds.map(id => limit(() => downloadSourceCode(id)));
        await Promise.all(tasks);

        page++;
        await new Promise(r => setTimeout(r, 1000)); // Nghỉ 1s
    }

    console.log("\n HOÀN THÀNH TOÀN BỘ!");
}

main();