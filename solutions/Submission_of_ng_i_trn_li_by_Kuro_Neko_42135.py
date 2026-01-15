/**
 * Problem: Submission of Đường đi trên ô lưới by Kuro_Neko
 * Submission ID: 42135
 * Language: Python 3
 * User: Kuro_Neko
 */

a,b=map(int,input().split())
A=[0]*a
for i in range(a):
    A[i]=list(map(int,input().split()))
F=[[0 for _ in range(b)] for i in range(a)]
for i in range (a):
    for j in range(b):
        if i==j==0:
            F[i][j]=A[i][j]
        elif i==0:
            F[i][j]= F[i][j-1] + A[i][j]
        elif j==0:
            F[i][j] = F[i-1][j] + A[i][j]
        else:
            F[i][j]= min(F[i][j-1],F[i-1][j])+ A[i][j]
print(F[a-1][b-1])

