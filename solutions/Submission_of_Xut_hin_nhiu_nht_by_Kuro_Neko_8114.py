/**
 * Problem: Submission of Xuất hiện nhiều nhất by Kuro_Neko
 * Submission ID: 8114
 * Language: Python 3
 * User: Kuro_Neko
 */

n=int(input())
A=list(map(int,input().split()))
B=dict({})
for i in A:
    if i in B:
        B[i]+=1
    else:
        B[i]=1
z=max(B.items(), key=lambda x:x[1])
for i in A:
    if B[i]==z[1]:
        print (i)
        break

