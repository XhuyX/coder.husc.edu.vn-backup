/**
 * Problem: Submission of Trồng lan by Kuro_Neko
 * Submission ID: 27890
 * Language: Python 3
 * User: Kuro_Neko
 */

from collections import Counter
n=int(input())
a=list(map(int,input().split()))
xx= Counter(a)
a.sort()
x=0
for i in range (n):
    x=max(x,a[i]+n-i)
print(x+1)

