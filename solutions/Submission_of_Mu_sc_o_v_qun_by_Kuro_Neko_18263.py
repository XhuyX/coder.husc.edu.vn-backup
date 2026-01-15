/**
 * Problem: Submission of Màu sắc, áo và quần by Kuro_Neko
 * Submission ID: 18263
 * Language: Python 3
 * User: Kuro_Neko
 */

from math import factorial
n=int(input())
if n==1:
    print(0)
else:
    print (factorial(n)//( factorial(n-2)))

