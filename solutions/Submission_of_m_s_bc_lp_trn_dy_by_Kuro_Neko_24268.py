/**
 * Problem: Submission of Đếm số bước lặp trên dãy by Kuro_Neko
 * Submission ID: 24268
 * Language: Python 3
 * User: Kuro_Neko
 */

n=int(input())
a=list(map(int,input().split()))
c=1
z=10**9
for i in range (n):
    if a[i]%2==1:
        c=0
        break
    else:
        x=0
        while a[i]%2==0:
            x+=1
            a[i]//=2
        if x<z:
            z=x
if c:
    print(z)
else:
    print(0)

