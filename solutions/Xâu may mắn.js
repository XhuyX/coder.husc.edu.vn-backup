// random bullshit go
function solve() {
    const firstLine = gets();
    if (!firstLine) return -1;
    
    const [n, m] = firstLine.trim().split(' ').map(Number);
    
    const s = gets().trim();
    const t = gets().trim();
    
    if (s === t) return 0;
    
    const lucky = new Set();
    for (let i = 0; i < m; i++) {
        const temp = gets().trim();
        lucky.add(temp);
    }
    lucky.add(t);
    
    const queue = [];
    queue.push([s, 0]);
    
    const visited = new Set();
    visited.add(s);
    
    let head = 0;
    while (head < queue.length) {
        const [curr, dist] = queue[head];
        head++;
        
        for (let i = 0; i < n; i++) {
            const originalChar = curr[i];
            const originalDigit = parseInt(originalChar);
            
            const nextChars = [
                String((originalDigit + 1) % 10),
                String((originalDigit + 9) % 10)
            ];
            
            for (const nextC of nextChars) {
                const newStr = curr.substring(0, i) + nextC + curr.substring(i + 1);
                
                if (newStr === t) return dist + 1;
                
                if (lucky.has(newStr) && !visited.has(newStr)) {
                    visited.add(newStr);
                    queue.push([newStr, dist + 1]);
                }
            }
        }
    }
    
    return -1;
}

const result = solve();
if (result === -1) {
    print(":(");
} else {
    print(result);
}
