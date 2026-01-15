/**
 * Problem: Submission of Đệ quy bản 4 by Kuro_Neko
 * Submission ID: 18019
 * Language: Python 3
 * User: Kuro_Neko
 */

import sys
from functools import lru_cache
sys.setrecursionlimit(150000)
n=int(input())
def res(n):
    if n<=100:
        return res(res(n+11))
    if n>=101:
        return n-10
print(res(n))

