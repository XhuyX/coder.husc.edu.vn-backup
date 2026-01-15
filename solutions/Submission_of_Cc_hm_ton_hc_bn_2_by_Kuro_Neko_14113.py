/**
 * Problem: Submission of Các hàm toán học bản 2 by Kuro_Neko
 * Submission ID: 14113
 * Language: Python 3
 * User: Kuro_Neko
 */

from math import*
x,k=map(float,input().split())
c=sqrt(abs(x))
a= c**4 + k**3
s=(log(a)/log(10))**3 + pow(cos(x),5)
print("{:.2f}".format(s))

