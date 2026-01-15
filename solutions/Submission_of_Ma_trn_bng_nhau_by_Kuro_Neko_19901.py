/**
 * Problem: Submission of Ma trận bằng nhau by Kuro_Neko
 * Submission ID: 19901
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

c=1

for i in range (a):
    for j in range (b):
        if A[i][j]== B[i][j]:
            continue
        else:
            c=0
            break
if c==1:
    print("Yes")
else:
    print("No")

