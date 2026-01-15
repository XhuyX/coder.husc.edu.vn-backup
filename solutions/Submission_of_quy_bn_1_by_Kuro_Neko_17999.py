/**
 * Problem: Submission of Đệ quy bản 1 by Kuro_Neko
 * Submission ID: 17999
 * Language: Python 3
 * User: Kuro_Neko
 */

import sys
from functools import lru_cache
sys.setrecursionlimit(150000)
n=int(input())
def res(n):
    if n==0:
        return 0
    return n+ res(n-1)
print(res(n))

