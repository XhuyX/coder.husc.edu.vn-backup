/**
 * Problem: Submission of Tổng ít nhất các số Fibonacci by Kuro_Neko
 * Submission ID: 43300
 * Language: Python 3
 * User: Kuro_Neko
 */

fibo=[0,1,1]
a=[]
for z in range(3,47):
    fibo.append(fibo[z-1]+ fibo[z-2])
Z=set(fibo)
n=int(input())
if n in Z:
    print (n,"=", n)
else:
    z=n
    print(n,'=',end=' ')
    for x in range (46,1,-1):
        if z< fibo[x]:
            continue
        else:
            z-=fibo[x]
            print(fibo[x],end=' ')
            if z!=0:
                print("+",end=' ')

