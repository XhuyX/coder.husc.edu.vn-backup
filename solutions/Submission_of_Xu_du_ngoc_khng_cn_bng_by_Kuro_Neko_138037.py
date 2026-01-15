/**
 * Problem: Submission of Xâu dấu ngoặc không cân bằng by Kuro_Neko
 * Submission ID: 138037
 * Language: Python 3
 * User: Kuro_Neko
 */

if __name__ == '__main__':
    s = input()
    prefix =ans= 0

    for char in s:
        if char == '(':
            prefix += 1
        elif char == ')':
            prefix -= 1
        if prefix < 0:
            ans += 1
            prefix += 2

    if prefix > 0:
        ans += prefix // 2

    print(ans)

