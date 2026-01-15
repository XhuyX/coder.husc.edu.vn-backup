/**
 * Problem: Submission of Giai thừa kép by Kuro_Neko
 * Submission ID: 14893
 * Language: Python 3
 * User: Kuro_Neko
 */

from math import *
n=int(input())
if n==0==1 :
    print(1)
else:
    s=1
    if n%2==0:
       for i in range (2,n+1,2):
           s*=i
    else:
        for i in range (3,n+1,2):
            s*=i
    print(s)

