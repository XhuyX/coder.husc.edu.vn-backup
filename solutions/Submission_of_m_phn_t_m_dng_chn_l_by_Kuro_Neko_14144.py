/**
 * Problem: Submission of Đếm phần tử âm, dương, chẵn, lẻ by Kuro_Neko
 * Submission ID: 14144
 * Language: Python 3
 * User: Kuro_Neko
 */

n=int(input())
a=list(map(int,input().split()))
am=duong=chan=le=0
for i in a:
    if i<0 :
        am+=1
    if i> 0:
        duong+=1
    if i%2==0:
        chan+=1
    if i%2==1:
        le+=1
print(am,duong,chan,le,sep='\n')

