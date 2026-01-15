/**
 * Problem: Submission of Đi siêu thị mua quà by Kuro_Neko
 * Submission ID: 84549
 * Language: Python 3
 * User: Kuro_Neko
 */

from math import comb

n,k = map(int,input().split())
A=list(map(int,input().split()))
print(comb(n+k-1,k),k*max(A))

