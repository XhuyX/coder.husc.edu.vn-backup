/**
 * Problem: Submission of Lãi suất kép by Kuro_Neko
 * Submission ID: 17253
 * Language: Python 3
 * User: Kuro_Neko
 */

from math import *
a,b,c=map(float,input().split())
n=0
while a<c:
    a+= (a*b)/100
    n+=1
print(n)

