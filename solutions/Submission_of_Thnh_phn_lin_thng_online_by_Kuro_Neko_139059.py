/**
 * Problem: Submission of Thành phần liên thông online by Kuro_Neko
 * Submission ID: 139059
 * Language: Python 3
 * User: Kuro_Neko
 */

import sys

def dfs(u, adj, vis):
    vis[u] = True
    for v in adj[u]:
        if not vis[v]:
            dfs(v, adj, vis)

def lienThong(adj, n):
    check = 0
    vis = [False] * (n + 1)
    for i in range(1, n + 1):
        if not vis[i]:
            check += 1
            dfs(i, adj, vis)
    return check


if __name__ == "__main__":
    sys.setrecursionlimit(10 ** 5)

    n, m = map(int, input().split())
    adj = {a: [] for a in range(1, n + 1)}

    l = [list(map(int, input().split())) for _ in range(m)]

    for _ in range(int(input())):
        a,b = map(int,input().split())
        a,b = min(a,b)-1, max(a,b)-1

        for i in range(0, a):
            adj[l[i][0]].append(l[i][1])
            adj[l[i][1]].append(l[i][0])

        for i in range(b + 1, len(l)):
            adj[l[i][0]].append(l[i][1])
            adj[l[i][1]].append(l[i][0])

        print(lienThong(adj, n))
        adj = {a: [] for a in range(1, n + 1)}

