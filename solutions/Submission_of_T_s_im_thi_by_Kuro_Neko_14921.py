/**
 * Problem: Submission of Tỷ số điểm thi by Kuro_Neko
 * Submission ID: 14921
 * Language: Python 3
 * User: Kuro_Neko
 */

from math import *
n=int(input())
a=list(map(int,input().split()))
b=list(map(int,input().split()))
x=y=0
for i in range (n):
    if a[i]> b[i]:
        x+=1
    if b[i]>a[i]:
        y+=1
print(x,y)

