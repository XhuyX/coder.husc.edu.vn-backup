/**
 * Problem: Submission of Hai chữ số cuối by Kuro_Neko
 * Submission ID: 8170
 * Language: Python 3
 * User: Kuro_Neko
 */

from math import *
a,b,c,d=map(int,input().split())
x=a*b%100
y=c*d%100
z=x*y
print(int(z/10%10),z%10,sep='')

