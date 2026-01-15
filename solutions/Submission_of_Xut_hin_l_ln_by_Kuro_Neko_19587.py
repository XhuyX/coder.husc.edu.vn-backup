/**
 * Problem: Submission of Xuất hiện lẻ lần by Kuro_Neko
 * Submission ID: 19587
 * Language: Python 3
 * User: Kuro_Neko
 */

from collections import Counter
n=int(input())
a=list(map(int,input().split()))
x= Counter(a)
for y in a:
    if x[y]%2==1:
        print(y)
        break

