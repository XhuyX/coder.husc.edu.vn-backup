/**
 * Problem: Submission of Kẹo và Bánh by Kuro_Neko
 * Submission ID: 83316
 * Language: Python 3
 * User: Kuro_Neko
 */

a,b,k = map(int,input().split())
if a>=k:
    print(a-k,b)
elif a-k+b>=0:
    print(0, a-k+b)
else:
    print(0,0)

