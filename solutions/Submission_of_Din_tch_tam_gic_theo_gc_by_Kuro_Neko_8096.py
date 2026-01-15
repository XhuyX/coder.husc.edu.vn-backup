/**
 * Problem: Submission of Diện tích tam giác theo góc by Kuro_Neko
 * Submission ID: 8096
 * Language: Python 3
 * User: Kuro_Neko
 */

from math import *
a,b,c=map(float,input().split())
s= (a *b * sin(c*3.14159/180))/2
print("{:.2f}".format(s))

