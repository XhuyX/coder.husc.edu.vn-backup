/**
 * Problem: Submission of Ước số chung lớn nhất by Kuro_Neko
 * Submission ID: 17168
 * Language: Python 3
 * User: Kuro_Neko
 */

n=int(input())
a=list(map(int,input().split()))
res =0
for i in range (1,n):
    if a[i]%2==1 and a[i-1]%2==1:
        res+=1
        a[i]=a[i-1]=0
for i in a:
    if i%2==1:
        res+=2
print("YES",res,sep='\n')

