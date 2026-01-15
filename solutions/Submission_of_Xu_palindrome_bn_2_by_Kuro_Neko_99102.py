/**
 * Problem: Submission of Xâu palindrome bản 2 by Kuro_Neko
 * Submission ID: 99102
 * Language: Python 3
 * User: Kuro_Neko
 */

from collections import Counter
for _ in range(int(input())):
    n=input()
    x =Counter(n)
    length=1
    for y in x:
        length+= x[y]//2 *2
    if length<= len(n):
        print(length)
    else:
        print(length-1)

