/**
 * Problem: Submission of Tính giá trị B by Kuro_Neko
 * Submission ID: 8098
 * Language: Python 3
 * User: Kuro_Neko
 */

from math import *
a=int(input())
if a>=3:
    s=int(pow(a,3) +2*a*a+ a*5)
    print(s);
else:
    if a>=1:
        s=int(pow(a,2)-2*a +4)
    else:
        s=int(5*a -8)
    print(s)

