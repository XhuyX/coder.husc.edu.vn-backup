/**
 * Problem: Submission of Tỷ lệ tổng và tích các chữ số by Kuro_Neko
 * Submission ID: 17327
 * Language: Python 3
 * User: Kuro_Neko
 */

n = input()
s = 0
t = 1
for i in range(len(n)):
    s += int(n[i])
    t *= int(n[i])
ts = t / s
print('%.3f' % ts)

