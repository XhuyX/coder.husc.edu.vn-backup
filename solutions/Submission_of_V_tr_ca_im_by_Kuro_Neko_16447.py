/**
 * Problem: Submission of Vị trí của điểm by Kuro_Neko
 * Submission ID: 16447
 * Language: Python 3
 * User: Kuro_Neko
 */

from math import *
a,b=map(float,input().split())
if a==b==0:
    print("Origem")
elif a==0:
    print("Eixo Y")
elif b==0:
    print("Eixo X")
else:
    if a>0 and b>0:
        print("Q1")
    elif a>0 and b<0:
        print("Q4")
    elif a<0 and b>0:
        print("Q2")
    elif a<0 and b<0:
        print("Q3")

