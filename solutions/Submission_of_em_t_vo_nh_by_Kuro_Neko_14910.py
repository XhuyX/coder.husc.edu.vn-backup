/**
 * Problem: Submission of Đem tủ vào nhà by Kuro_Neko
 * Submission ID: 14910
 * Language: Python 3
 * User: Kuro_Neko
 */

from math import *
a,b,c,x,y=map(int,input().split())
if (a <= x and b<=y) or (a<=x and c<=y) or (a<= y and b<=x ) or (a<=y and c<=x)or (b<=x and c<=y) or (b<=y and c<= x):
    print("Yes")
else:print("No")

