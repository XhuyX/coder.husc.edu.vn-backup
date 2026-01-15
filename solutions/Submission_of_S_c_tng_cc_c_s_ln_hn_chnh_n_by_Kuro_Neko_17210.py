/**
 * Problem: Submission of Số có tổng các ước số lớn hơn chính nó by Kuro_Neko
 * Submission ID: 17210
 * Language: Python 3
 * User: Kuro_Neko
 */

from math import *
n=int(input())
def check(n):
    s=1
    for i in range (2,isqrt(n)+1):
        if n%i==0:
            s+=i
            if i!= n/i:
                s+=n//i
    if s>=n:
        return 1
    return 0
if check(n):
    print("YES")
else:
    print("NO")

