/**
 * Problem: Submission of Chữ Hoa chữ thường by Kuro_Neko
 * Submission ID: 8033
 * Language: Python 3
 * User: Kuro_Neko
 */

from sys import stdin
for s in stdin:
    t=h=0
    for i in s:
        if i.islower():
            t+=1
        if i.isupper():
            h+=1
    if t >= h:
        print(s.lower())
    else:
        print(s.upper())

