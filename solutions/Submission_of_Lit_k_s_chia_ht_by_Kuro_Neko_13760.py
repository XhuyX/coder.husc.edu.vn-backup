/**
 * Problem: Submission of Liệt kê số chia hết by Kuro_Neko
 * Submission ID: 13760
 * Language: Python 3
 * User: Kuro_Neko
 */

import sys
a,b,c=map(int,input().split())
for i in range (min(b,c),a+1):
    if i% b== 0 or i%c==0:
        print(i,end=' ')

