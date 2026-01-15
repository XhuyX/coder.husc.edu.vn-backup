/**
 * Problem: Submission of Ma trận chuyển vị by Kuro_Neko
 * Submission ID: 19668
 * Language: Python 3
 * User: Kuro_Neko
 */

a,b=map(int,input().split())
A=[0]*a
for i in range(a):
    A[i]=list(map(int,input().split()))
for i in range (b):

    for j in range (a):
        print(A[j][i],end=' ')
    print()

