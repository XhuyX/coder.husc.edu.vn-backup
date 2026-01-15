/**
 * Problem: Submission of Số Armstrong by Kuro_Neko
 * Submission ID: 18989
 * Language: Python 3
 * User: Kuro_Neko
 */

n = int(input())
a = input().split()
ars = 0
m = 0
for i in range(n):
    for t in range(len(a[i])):
        s = a[i]
        m += int(s[t])**len(a[i])
    if m == int(a[i]):
        ars += 1
    m = 0
print(ars)

