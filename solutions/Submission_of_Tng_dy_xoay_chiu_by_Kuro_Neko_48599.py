/**
 * Problem: Submission of Tổng dãy xoay chiều by Kuro_Neko
 * Submission ID: 48599
 * Language: Python 3
 * User: Kuro_Neko
 */

a,b=map(int,input().split())
A=list(map(int,input().split()))
B=list(map(int,input().split()))
A=A[a-(b%a):None] + A[:a-(b%a)]

B=B[b:None] + B[None:b]
for i in range(a):
    print(A[i]+B[i],end=' ')

