/**
 * Problem: Submission of Ma trận đơn vị by Kuro_Neko
 * Submission ID: 24246
 * Language: Python 3
 * User: Kuro_Neko
 */

n=int(input())
A=[0]*n
for i in range (n):
    A[i]=list(map(int,input().split()))
c=1
for i in range (n):
    for j in range (n):
        if i==j and A[i][j]!=1:
            c=0
            break
        elif i!=j and A[i][j]!=0:
            c=0
            break
if c:
    print("Yes")
else:
    print("No")

