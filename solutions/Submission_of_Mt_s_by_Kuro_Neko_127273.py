/**
 * Problem: Submission of Mất số by Kuro_Neko
 * Submission ID: 127273
 * Language: Python 3
 * User: Kuro_Neko
 */

from math import gcd
for _ in range(int(input())):
    b,d=map(int,input().split())
    res= int(b/(d/gcd(b,d)))
    if b % (d / gcd(b, d))==0:
        res-=1
    print(res)

