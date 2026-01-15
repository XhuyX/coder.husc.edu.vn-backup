/**
 * Problem: Submission of Trồng lan by Kuro_Neko
 * Submission ID: 27900
 * Language: Python 3
 * User: Kuro_Neko
 */

n=int(input())
a=list(map(int,input().split()))

a.sort()
x=0
for i in range (n):
    x=max(x,a[i]+n-i)
print(x+1)

