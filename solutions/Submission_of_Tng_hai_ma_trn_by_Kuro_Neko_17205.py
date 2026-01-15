/**
 * Problem: Submission of Tổng hai ma trận by Kuro_Neko
 * Submission ID: 17205
 * Language: Python 3
 * User: Kuro_Neko
 */

a,b=map(int,input().split())
A=[0]*a
B=[0]*a
for i in range (a):
    A[i]=list(map(int,input().split()))
for i in range (a):
    B[i]=list(map(int,input().split()))
for i in range (a):
    for j in range (b):
        A[i][j]=A[i][j]+B[i][j]
for x in A:
    print(*x)

