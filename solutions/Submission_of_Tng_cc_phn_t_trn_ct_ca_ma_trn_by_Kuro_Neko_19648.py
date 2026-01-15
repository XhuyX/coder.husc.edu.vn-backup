/**
 * Problem: Submission of Tổng các phần tử trên cột của ma trận by Kuro_Neko
 * Submission ID: 19648
 * Language: Python 3
 * User: Kuro_Neko
 */

a,b=map(int,input().split())
A=[0]*a
for i in range(a):
    A[i]=list(map(int,input().split()))
for i in range (b):
    s=0
    for j in range (a):
       s+=A[j][i]
    print(s,end=' ')

