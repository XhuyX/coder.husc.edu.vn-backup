/**
 * Problem: Submission of Xếp chổ ngồi Hamilton by Kuro_Neko
 * Submission ID: 137739
 * Language: Python 3
 * User: Kuro_Neko
 */

from math import *
for _ in range(int(input())):
    n = int(input())
    A=[0]
    if (n==3):
        print("1 2 3 1")
    else:
        k = (n - 1) // 2;
        for i in range(1, n + 1):
            A.append(i)
            print(i, end=' ')
        print(1)
        k -= 1
        while (k):
            print(1, end=' ')
            for i in range(2, n + 1):
                if A[i] == 2:
                    A[i] = 3
                elif A[i] == n:
                    A[i] = n - 1;
                elif A[i] % 2 == 0:
                    A[i] -= 2
                else:
                    A[i] += 2
                print(A[i], end=' ')
            print(1)
            k -= 1

