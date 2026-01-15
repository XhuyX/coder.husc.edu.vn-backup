/**
 * Problem: Submission of Cân bằng chân bàn by Kuro_Neko
 * Submission ID: 24224
 * Language: Python 3
 * User: Kuro_Neko
 */

from math import *

for _ in range(int(input())):
    a1,a2,a3,a4,b = list(map(int, input().split()))
    a=[a1,a2,a3,a4]
    if min(a)==max(a):
        print("Yes")
    else:
        for i in range (len(a)):
            if a[i]<max(a):
                a[i]+=b
                break
        if max(a)==min(a):
            print("Yes")
        else:
            print("No")

