/**
 * Problem: Submission of Khoảng cách Euclide by Kuro_Neko
 * Submission ID: 8095
 * Language: Python 3
 * User: Kuro_Neko
 */

from math import *
a,b,c,d=map(int,input().split())
x=pow(c-a,2)
y=pow(d-b,2)
z=sqrt(x+y)
print("{:.9f}".format(z))

