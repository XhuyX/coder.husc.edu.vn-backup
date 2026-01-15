/**
 * Problem: Submission of Tổng chữ số chia hết bởi n by Kuro_Neko
 * Submission ID: 14157
 * Language: Python 3
 * User: Kuro_Neko
 */

from math import *
n=int(input())
def sol(n):
    z=n
    b=0
    while z:
       b+= z%10
       z//=10
    if n%b==0:
        return 1
    return 0
if sol(n):
    print("Yes")
else:
    print("No")

