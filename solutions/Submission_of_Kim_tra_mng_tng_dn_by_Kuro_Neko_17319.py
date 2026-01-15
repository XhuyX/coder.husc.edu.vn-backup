/**
 * Problem: Submission of Kiểm tra mảng tăng dần by Kuro_Neko
 * Submission ID: 17319
 * Language: Python 3
 * User: Kuro_Neko
 */

n=int(input())
a=list(map(int,input().split()))
check=1
if n==1:
    print("Yes")
elif n>=2:
    if a[1]<a[0]:
        print("No")
    else:
        for i in range (2,n):
            if a[i]<a[i-1]:
                check=0
                break
        if check:
            print("Yes")
        else:
            print("No")

