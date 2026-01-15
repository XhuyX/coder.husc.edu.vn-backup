/**
 * Problem: Submission of Truy vấn tổng by Kuro_Neko
 * Submission ID: 83389
 * Language: Python 3
 * User: Kuro_Neko
 */

for _ in range(int(input())):
    a,b= map(int ,input().split())
    x= a%9
    if (x==0):x=9
    y=b%9
    if (y==0):y=9
    z= b-a+1
    sum=0
    while x!=10:
        sum+=x
        x+=1
        z-=1
    if z==0:
        print(sum)
    else:

        sum+= 45*(z//9)
        z%=9
        while z>0:
            sum+=y
            y-=1
            if y==0:y=9
            z-=1
        print(sum)

