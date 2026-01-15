/**
 * Problem: Submission of Sắp xếp dãy số by Kuro_Neko
 * Submission ID: 28732
 * Language: Python 3
 * User: Kuro_Neko
 */

from math import *
n=int(input())
a=list (map(int,input().split()))
def qsort(a):
    if len(a)<=1:
        return a
    mid = a[len(a)//2]
    left=[x for x in a if x<mid]
    inn=[x for x in a if x ==mid]
    right = [x for x in a if x > mid]
    return qsort(left) + inn + qsort(right)
print(*qsort(a))

