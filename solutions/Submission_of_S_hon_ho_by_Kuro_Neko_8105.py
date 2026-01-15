/**
 * Problem: Submission of Số hoàn hảo by Kuro_Neko
 * Submission ID: 8105
 * Language: Python 3
 * User: Kuro_Neko
 */

from math import*
n=int(input())
def check(n):
    if n<=1:
        print("No")
        return 0
    A=[1]
    for i in range (2,isqrt(n)+1):
        if n%i==0:
            A.append(i)
            if i!= n//i:
                A.append(n//i)
    if sum(A)==n:
        print("Yes")
        print(*sorted(A))

    else:
        print("No")
    return 0
check(n)

