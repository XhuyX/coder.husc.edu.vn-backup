/**
 * Problem: Submission of Xâu có ký tự khác nhau by Kuro_Neko
 * Submission ID: 143106
 * Language: Python 3
 * User: Kuro_Neko
 */

n = input()
a = len(n)
B = set(n)
if len(B) == a:
    print("yes")
else:
    print("no")

