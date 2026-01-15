/**
 * Problem: Submission of Vẽ và đếm hình chữ nhật by Kuro_Neko
 * Submission ID: 97907
 * Language: Python 3
 * User: Kuro_Neko
 */

import sys
sys.setrecursionlimit(10**5)
a,b=map(int,input().split())
A=[]
for i in range(a):
    A.append(list(map(str,input())))
path=[[-1,-1],[-1,0], [-1,1],[0,-1],[0,1],[1,-1],[1,0],[1,1]]
def covid (i,j):
    global cnt
    A[i][j]='.'
    for x,y in path:
        x1=i+x
        y1=j+y
        if 0<= x1 < a and 0<= y1 <b and A[x1][y1]=='*':
            covid(x1,y1)

cnt=0
for i in range (a):
    for j in range(b):
        if A[i][j]=='*':
            covid(i,j)
            cnt+=1
print(cnt)

