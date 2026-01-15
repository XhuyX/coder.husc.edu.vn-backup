/**
 * Problem: Submission of Tổng hai chéo ma trận bản 1 by Kuro_Neko
 * Submission ID: 19945
 * Language: Python 3
 * User: Kuro_Neko
 */

from math import *
a=int(input())
A=[0]*a
for i in range (a):
    A[i]=list(map(int,input().split()))
s=l=0
r=a-1
for i in A:
    if l!=r:
        s+= i[l]+ i[r]
    else:
        s+=i[l]
    l+=1
    r-=1
print(s)

