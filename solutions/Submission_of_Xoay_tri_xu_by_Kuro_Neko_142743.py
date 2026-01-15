/**
 * Problem: Submission of Xoay trái xâu by Kuro_Neko
 * Submission ID: 142743
 * Language: Python 3
 * User: Kuro_Neko
 */

n = int(input())
s= input()
n = n % len(s)
print(s[n:] + s[:n])

