/**
 * Problem: Submission of Đồ thị Euler by Kuro_Neko
 * Submission ID: 87203
 * Language: Python 3
 * User: Kuro_Neko
 */

def lienthong(graph, start):
    visited = set()
    stack = [start]
    while stack:
        dinh = stack.pop()
        if dinh not in visited:
            visited.add(dinh)
            stack.extend([lancan for lancan in graph[dinh] if lancan not in visited])
    return len(visited) == len(graph)
a,b=map(int,input().split())
graph=dict()
for x in range(1,a+1):
    graph[x]=[]
for _ in range(b):
    x,y= map(int,input().split())
    graph[x].append(y)
    graph[y].append(x)
c=False
for x in graph:
    if len(graph[x])%2!=0 or len(graph[x])<=1:
        c=True
if(c):
    print("No")
else:
    pass
    start_vertex= 1
    if lienthong(graph,start_vertex):
        print("Yes")
    else:
        print("No")

