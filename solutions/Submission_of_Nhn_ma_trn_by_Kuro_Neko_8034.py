/**
 * Problem: Submission of Nhân ma trận by Kuro_Neko
 * Submission ID: 8034
 * Language: Python 3
 * User: Kuro_Neko
 */

m,n,p=map(int,input().split())
a=[0]*m
b=[0]*n
c=[[0 for i in range (p)] for i in range (m)]
for i in range (m):
    a[i]=list(map(int,input().split()))
for i in range (n):
    b[i]=list(map(int,input().split()))
for i in range (m):
    for j in range (p):
        for k in range (n):
            c[i][j]+=a[i][k]*b[k][j]
for x in c:
    print (*x)

