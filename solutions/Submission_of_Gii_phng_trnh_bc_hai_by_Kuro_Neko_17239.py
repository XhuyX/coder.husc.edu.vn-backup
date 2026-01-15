/**
 * Problem: Submission of Giải phương trình bậc hai by Kuro_Neko
 * Submission ID: 17239
 * Language: Python 3
 * User: Kuro_Neko
 */

from math import *
a, b, c = map(float,input().split())
delta = b*b - 4*a*c
if delta == 0:
    result = -b/(2*a)
    print("{:.4f}".format(result))
elif delta > 0:
    x1 = (-b + sqrt(delta))/(2*a)
    x2 = (-b - sqrt(delta))/(2*a)
    print("{:.4f}".format(x1))
    print("{:.4f}".format(x2))
else:
    print("No Solution")

