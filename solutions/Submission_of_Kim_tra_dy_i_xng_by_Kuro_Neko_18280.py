/**
 * Problem: Submission of Kiểm tra dãy đối xứng by Kuro_Neko
 * Submission ID: 18280
 * Language: Python 3
 * User: Kuro_Neko
 */

n=int(input())
a=list(map(int,input().split()))
l=0
check=1
r=n-1
while l<=r:
    if a[l]!=a[r]:
        check=0
        break
    l+=1
    r-=1
if check:
    print("Yes")
else:
    print("No")

