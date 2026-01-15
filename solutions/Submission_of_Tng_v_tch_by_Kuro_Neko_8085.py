/**
 * Problem: Submission of Tổng và tích by Kuro_Neko
 * Submission ID: 8085
 * Language: Python 3
 * User: Kuro_Neko
 */

from math import *
a,b=map(int,input().split())
x=int(a/1000)* int(b/1000)
y=a%10 +b%10
print(y,x,sep='\n')

