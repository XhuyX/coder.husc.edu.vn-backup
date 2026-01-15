/**
 * Problem: Submission of Mảng tăng dần by Kuro_Neko
 * Submission ID: 149357
 * Language: Python 3
 * User: Kuro_Neko
 */

if __name__ == '__main__':
    n = int(input())
    A= list(map(int,input().split()))
    s=0
    for i in range(1,n):
        if A[i]<A[i-1]:
            a= A[i-1]-A[i]
            A[i]+=a
            s+=a
    print(s)

