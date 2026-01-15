/**
 * Problem: Submission of Khoảng cách giá trị Min - Max by Kuro_Neko
 * Submission ID: 17323
 * Language: Python 3
 * User: Kuro_Neko
 */

n=int(input())
a=list(map(int,input().split()))
ma=max(a)
mi=min(a)
print(abs(a.index(ma)-a.index(mi)))

