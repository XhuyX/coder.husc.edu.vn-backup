/**
 * Problem: Submission of In dãy sau khi sắp thứ tự by Kuro_Neko
 * Submission ID: 17378
 * Language: Python 3
 * User: Kuro_Neko
 */

a,b,c=map(int,input().split())
A=list(map(int,input().split()))
A.sort()
C=set({})
for i in range(b):
    C.add(A[i])
for i in range (a-c,a):
    C.add(A[i])
C=list(C)
C=sorted(C)
print(*C)

