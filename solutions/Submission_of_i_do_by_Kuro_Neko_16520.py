/**
 * Problem: Submission of Đi dạo by Kuro_Neko
 * Submission ID: 16520
 * Language: Python 3
 * User: Kuro_Neko
 */

from math import *
a=[1,1,2,4]
for i in range (4,61):
    a.append(a[i-1]+ a[i-2]+a[i-3])
for i in range (int(input())):
    x,y=map(int,input().split())
    print(a[y-x])

