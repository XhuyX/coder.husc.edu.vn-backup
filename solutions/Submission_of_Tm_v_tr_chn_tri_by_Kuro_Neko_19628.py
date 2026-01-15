/**
 * Problem: Submission of Tìm vị trí chèn trái by Kuro_Neko
 * Submission ID: 19628
 * Language: Python 3
 * User: Kuro_Neko
 */

a,b=map(int,input().split())
A=list(map(int,input().split()))
c=0
for i in range (a):
    if A[i]>= b:
        print(i+1)
        c=1
        break
if c:
    pass
else:
    print(a+1)

