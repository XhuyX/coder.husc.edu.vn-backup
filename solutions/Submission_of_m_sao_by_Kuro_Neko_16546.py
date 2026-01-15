/**
 * Problem: Submission of Đếm sao by Kuro_Neko
 * Submission ID: 16546
 * Language: Python 3
 * User: Kuro_Neko
 */

from math import *
for i in range (int(input())):
    x,y=map(int,input().split())
    namtheki = y//100 - x//100
    if x%100==0:
        namtheki+=1
    namnhuan4 = y//400 - x//400
    if x%400==0:
        namnhuan4+=1
    namtheki-=namnhuan4
    tatCaNamNhuan= y//4 -x//4
    if x%4==0:
        tatCaNamNhuan+=1
    print(tatCaNamNhuan-namtheki)

