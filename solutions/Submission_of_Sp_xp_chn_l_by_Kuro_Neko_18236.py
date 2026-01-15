/**
 * Problem: Submission of Sắp xếp chẵn, lẻ by Kuro_Neko
 * Submission ID: 18236
 * Language: Python 3
 * User: Kuro_Neko
 */

n=int(input())
a=list(map(int,input().split()))
a.sort()
s=''
for x in a:
    if x%2==0:
        print(x,end=' ')
    else:
        s+= str(x)+' '

print(s)

