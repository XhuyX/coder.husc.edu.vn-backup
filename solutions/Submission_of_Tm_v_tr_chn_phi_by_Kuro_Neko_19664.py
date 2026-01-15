/**
 * Problem: Submission of Tìm vị trí chèn phải by Kuro_Neko
 * Submission ID: 19664
 * Language: Python 3
 * User: Kuro_Neko
 */

a,b=map(int,input().split())
A=list(map(int,input().split()))
if b> A[a-1]:
    print(a+1)
else:
    c=0
    for i in range (a-1,-1,-1):
        if b>=A[i]:
            print(i+2)
            c=1
            break
    if c:
        pass
    else:
        print(1)

