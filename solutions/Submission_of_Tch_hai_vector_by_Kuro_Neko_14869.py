/**
 * Problem: Submission of Tích hai vector by Kuro_Neko
 * Submission ID: 14869
 * Language: Python 3
 * User: Kuro_Neko
 */

from math import *
n=int(input())
a=list(map(int,input().split()))
b=list(map(int,input().split()))
s=0
for i in range (n):
    s+= a[i]*b[i]
if (s==0):
    print("Yes")
else:
    print("No")

