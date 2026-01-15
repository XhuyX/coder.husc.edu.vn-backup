/**
 * Problem: Submission of Đệ quy bản 2 by Kuro_Neko
 * Submission ID: 18004
 * Language: Python 3
 * User: Kuro_Neko
 */

import sys
from functools import lru_cache
sys.setrecursionlimit(150000)
a,b,c,n=map(int,input().split())
def res(a,b,c,n):
    if n==0:
        return a
    return res(a,b,c,n-1) + b*n +c
print(res(a,b,c,n))

