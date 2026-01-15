/**
 * Problem: Submission of Bài toán cái túi by Kuro_Neko
 * Submission ID: 98681
 * Language: Python 3
 * User: Kuro_Neko
 */

n,W= map(int, input().split())
A=[[] for _ in range(4)]
base =0
for i in range(n):
    w,v= map(int,input().split())
    if i==0: base =w
    A[w-base].append(v)
for i in range(4):
    A[i].sort()
    A[i].append(0)
    A[i].reverse()
    for j in range(1,len(A[i])):
        A[i][j]+=A[i][j-1]
ans=0
for i in range(len(A[0])):
    for j in range(len(A[1])):
        for k in range(len(A[2])):
            for l in range(len(A[3])):
                if i*base + j *(base+1) + k*(base+2) + l*(base+3)<=W:
                    ans = max(ans, A[0][i] + A[1][j] + A[2][k] + A[3][l])
print(ans)

