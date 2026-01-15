/**
 * Problem: Submission of Tổng liên tiếp bằng n by Kuro_Neko
 * Submission ID: 89822
 * Language: Python 3
 * User: Kuro_Neko
 */

x=int(input())
n=1
while n*(n-1)//2<=x:
    n += 1
    r = x - n * (n - 1) // 2
    if r % n: continue
    if r <= 0: continue
    r//=n
    print(r, r+n-1)

