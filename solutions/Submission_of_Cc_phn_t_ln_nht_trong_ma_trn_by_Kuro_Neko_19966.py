/**
 * Problem: Submission of Các phần tử lớn nhất trong ma trận by Kuro_Neko
 * Submission ID: 19966
 * Language: Python 3
 * User: Kuro_Neko
 */

from math import *
a,b=map(int,input().split())
A=[0]*a
for i in range (a):
    A[i]=list(map(int,input().split()))

for i in A:
    print(max(i),end=' ')
print()
for i in range (b):
    ma =A[0][i]
    for j in range (a):
        ma =max(ma,A[j][i])
    print(ma,end=' ')

