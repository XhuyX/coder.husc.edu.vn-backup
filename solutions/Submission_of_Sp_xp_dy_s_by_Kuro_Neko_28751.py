/**
 * Problem: Submission of Sắp xếp dãy số by Kuro_Neko
 * Submission ID: 28751
 * Language: Python 3
 * User: Kuro_Neko
 */

from math import *
n=int(input())
a=list (map(int,input().split()))
def msort(a):
    if len(a)<=1:
        return a
    m = len(a)//2
    left=a[:m]
    right= a[m:]
    left=msort(left)
    right=msort(right)
    return merge(left,right)
def merge(left,right):
    res=[]
    i=j=0
    while i<len(left) and j<len(right):
        if left[i]<right[j]:

            res.append(left[i])
            i += 1
        else:

            res.append(right[j])
            j += 1
    res.extend(left[i:])
    res.extend(right[j:])
    return res
print(*msort(a))

