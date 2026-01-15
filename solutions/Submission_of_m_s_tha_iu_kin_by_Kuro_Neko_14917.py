/**
 * Problem: Submission of Đếm số thỏa điều kiện by Kuro_Neko
 * Submission ID: 14917
 * Language: Python 3
 * User: Kuro_Neko
 */

n = int(input())
a = list(map(int, input().split()))
t = 0
for i in range(n):
    if a[i]%2 == 0 or (a[i] < 0 and a[i]%3 == 0):
        t += 1
print(t)

