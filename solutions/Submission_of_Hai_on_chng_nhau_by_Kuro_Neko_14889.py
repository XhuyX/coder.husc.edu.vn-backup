/**
 * Problem: Submission of Hai đoạn chồng nhau by Kuro_Neko
 * Submission ID: 14889
 * Language: Python 3
 * User: Kuro_Neko
 */

from math import *
a,b,c,d=map(int,input().split())
if b-c>=0:
    if (d>b):
        if (c>a):
            print(c,b)
        else:
            print(a,b)
    else:
        if (c>a):
            print(c,d)
        else:
            print(a,d)
else:
    print(-1)

