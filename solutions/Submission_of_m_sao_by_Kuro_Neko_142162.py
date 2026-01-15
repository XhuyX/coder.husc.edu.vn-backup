/**
 * Problem: Submission of Đếm sao by Kuro_Neko
 * Submission ID: 142162
 * Language: Python 3
 * User: Kuro_Neko
 */

from math import *
def nn(n):

    if n % 400 == 0 or (n % 4 == 0 and n % 100 != 0):
        return 1
    return 0
for i in range (int(input())):
    a,b=map(int,input().split())
    s= (abs((( (b//4-a//4) - (b//100-a//100))+ (b//400-a//400))))

    if nn(a):
        s+=1
    else:
        pass
    print(s)

