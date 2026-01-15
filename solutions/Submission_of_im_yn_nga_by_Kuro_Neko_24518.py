/**
 * Problem: Submission of Điểm yên ngựa by Kuro_Neko
 * Submission ID: 24518
 * Language: Python 3
 * User: Kuro_Neko
 */

from collections import  Counter
a,b=map(int,input().split())
A=[0]*a
for i in range (a):
    A[i]=list(map(int,input().split()))
c=0
s=''
for i in range(a):
    for j in range  (b):
        if A[i][j]== min (A[i]):
            ma=A[0][j]
            for k in range (1,a):
                ma=max(ma,A[k][j])
            if A[i][j]==ma:
                c=1
                s+="("+ str(i+1) + ","+ str(j+1)+"); "


if c:
    print("Cac phan tu yen ngua la:")
    print(s)
else:
    print("Khong co phan tu yen ngua")

