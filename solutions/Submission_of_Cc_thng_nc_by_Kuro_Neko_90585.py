/**
 * Problem: Submission of Các thùng nước by Kuro_Neko
 * Submission ID: 90585
 * Language: Python 3
 * User: Kuro_Neko
 */

N = 10005
parent = [0] * N
def timgoc(v):
    if parent[v]!= v:
        parent[v]= timgoc(parent[v])
    return  parent[v]

def goc(v):
    parent [v]=v

for i in range(N):
    goc(i)

try:
    for _ in range(int(input())):
        x,y,z= map(int,input().split())
        if z==2:
            if timgoc(x)!=timgoc(y):
                print(0)
            else:
                print(1)
        else:
            x= timgoc(x)
            y = timgoc(y)
            if parent[x] != parent[y]: parent[x]=y
except:
    pass

