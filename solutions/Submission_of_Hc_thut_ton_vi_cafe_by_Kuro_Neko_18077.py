/**
 * Problem: Submission of Học thuật toán với cafe by Kuro_Neko
 * Submission ID: 18077
 * Language: Python 3
 * User: Kuro_Neko
 */

n=int(input())
s=input()
time=c=l=0
while l<=len(s)-1:
    if s[l]=='1':
        c=2
        time +=1
    else:
        if c>0:
            c-=1
            time +=1
    l+=1
print(time)

