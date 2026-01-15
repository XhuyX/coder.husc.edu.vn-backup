/**
 * Problem: Submission of Điền số Lucas by Kuro_Neko
 * Submission ID: 19636
 * Language: Python 3
 * User: Kuro_Neko
 */

n=int(input())
if n==0:
    print(2)
elif n==1:
    print (2,1)
else:
    l1,l2=2,1
    s=0
    print(2,1,end=' ')
    for i in range (1,n):
        s=l1+l2
        l1=l2
        l2=s
        print(s,end=' ')

