/**
 * Problem: Submission of Xâu palindrome bản 2 by Kuro_Neko
 * Submission ID: 99100
 * Language: Python 3
 * User: Kuro_Neko
 */

from collections import Counter
for _ in range(int(input())):
    n=input()
    x =Counter(n)
    length=1
    for y in x:
        x[y]//=2
        length+= x[y]*2

    print(min(length,len(n)))

