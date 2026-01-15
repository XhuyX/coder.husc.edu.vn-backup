/**
 * Problem: Submission of Tổng dãy số trừ phần tử max by Kuro_Neko
 * Submission ID: 14139
 * Language: Python 3
 * User: Kuro_Neko
 */

from collections import Counter
n=int(input())
a=list(map(int,input().split()))
a.sort(reverse=True)
x=Counter(a)

print(sum(a) - (a[0]* x[a[0]]))

