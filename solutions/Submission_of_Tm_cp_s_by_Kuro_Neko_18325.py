/**
 * Problem: Submission of Tìm cặp số by Kuro_Neko
 * Submission ID: 18325
 * Language: Python 3
 * User: Kuro_Neko
 */

from math import *
n=int(input())
for i in range (1,201):
    for j in range (1,201):
        if (i+j)*n==(i*j):
            print(i,j)

