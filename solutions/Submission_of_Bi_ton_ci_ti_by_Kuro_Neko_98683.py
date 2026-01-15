/**
 * Problem: Submission of Bài toán cái túi by Kuro_Neko
 * Submission ID: 98683
 * Language: Python 3
 * User: Kuro_Neko
 */

n, W = map(int, input().split())
A = [[] for _ in range(4)]
base,v =map(int, input().split())
A[0].append(v)
for i in range(1,n):
    w, v = map(int, input().split())
    A[w - base].append(v)

for i in range(4):
    A[i].sort(reverse=True)
    A[i].insert(0,0)
    for j in range(1, len(A[i])):
        A[i][j] += A[i][j - 1]

ans=0
for i in range(len(A[0])):
    for j in range(len(A[1])):
        for k in range(len(A[2])):
            for l in range(len(A[3])):
                if i*base + j *(base+1) + k*(base+2) + l*(base+3)<=W:
                    ans = max(ans, A[0][i] + A[1][j] + A[2][k] + A[3][l])
print(ans)

