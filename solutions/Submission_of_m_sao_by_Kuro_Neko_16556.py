/**
 * Problem: Submission of Đếm sao by Kuro_Neko
 * Submission ID: 16556
 * Language: Python 3
 * User: Kuro_Neko
 */

from math import *
def nn(n):

    if n % 400 == 0 or (n % 4 == 0 and n % 100 != 0):
        return 1
    return 0
for i in range (int(input())):
    x,y=map(int,input().split())
    s= (y//4 - y//100 + y//400) -(x//4- x//100 + x//400)
    if nn(x):
        s+=1
    else:
        pass
    print(s)

