/**
 * Problem: Submission of Ốc sên trèo cây by Kuro_Neko
 * Submission ID: 18211
 * Language: Python 3
 * User: Kuro_Neko
 */

h,a,b=map(int,input().split())
if a<=b and b<h:
    print(-1)
else:
    day=cur=0
    while cur<h:
        day+=1
        cur+=a
        if cur>=h:
            break
        cur-=b
    print(day)

