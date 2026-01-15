/**
 * Problem: Submission of Thứ hạng của các phần tử của dãy by Kuro_Neko
 * Submission ID: 25858
 * Language: Python 3
 * User: Kuro_Neko
 */

n=int(input())
A=list(map(int,input().split()))
rank={ x : 0 for x in A}

B=sorted(A,reverse=True)

for j in range(n):
    if(rank[B[j]])==0:
        rank[B[j]]=j+1

for i in A:
    print(rank[i])

