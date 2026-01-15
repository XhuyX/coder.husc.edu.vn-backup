/**
 * Problem: Submission of Tổng nợ của công nhân by Kuro_Neko
 * Submission ID: 16420
 * Language: Python 3
 * User: Kuro_Neko
 */

from math import *
a=input()
b=list(map(int,input().split()))
s=0
for i in b:
    if i<0:
        s+=i
print(s)

