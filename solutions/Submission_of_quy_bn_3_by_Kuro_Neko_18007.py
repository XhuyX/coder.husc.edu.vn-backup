/**
 * Problem: Submission of Đệ quy bản 3 by Kuro_Neko
 * Submission ID: 18007
 * Language: Python 3
 * User: Kuro_Neko
 */

import sys
from functools import lru_cache
sys.setrecursionlimit(150000)
m,n=map(int,input().split())
def res(m,n):
    if m==0:
        return n+1
    if m>0 and n==0:
        return res(m-1,1)
    return res(m-1,res(m,n-1))
print(res(m,n))

