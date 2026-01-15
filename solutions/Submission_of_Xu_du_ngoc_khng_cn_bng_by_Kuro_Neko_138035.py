/**
 * Problem: Submission of Xâu dấu ngoặc không cân bằng by Kuro_Neko
 * Submission ID: 138035
 * Language: Python 3
 * User: Kuro_Neko
 */

import sys


if __name__ == '__main__':

    s = input()
    cnt = 0
    op = 0

    for char in s:
        if char == ')':
            op -= 1
        else:
            if op < 0:
                op = -op
                cnt += op // 2
                if op % 2 != 0:
                    op = 2
                    cnt += 1
                else:
                    op = 1
            else:
                op += 1

    if op < 0:
        op = -op
    if op % 2 != 0:
        op += 1
    cnt += op // 2

    print(cnt)

