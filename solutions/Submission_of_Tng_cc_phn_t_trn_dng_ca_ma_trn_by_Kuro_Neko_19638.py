/**
 * Problem: Submission of Tổng các phần tử trên dòng của ma trận by Kuro_Neko
 * Submission ID: 19638
 * Language: Python 3
 * User: Kuro_Neko
 */

a,b=map(int,input().split())
A=[0]*a
for i in range(a):
    A[i]=list(map(int,input().split()))
for x in A:
    print (sum(x),end=' ')

