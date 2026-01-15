/**
 * Problem: Submission of Đệ quy bản 5 by Kuro_Neko
 * Submission ID: 18042
 * Language: Python 3
 * User: Kuro_Neko
 */

import sys
from functools import lru_cache
sys.setrecursionlimit(150000)
n,m=map(int,input().split())
def res(m,n):
    if m==0 or m==n:
        return 1
    if n>m and m>0:
        return res(m-1,n-1) + res(m,n-1)
print(res(m,n))

