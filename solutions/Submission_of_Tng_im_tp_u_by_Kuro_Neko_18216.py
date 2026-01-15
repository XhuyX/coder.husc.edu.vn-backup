/**
 * Problem: Submission of Tổng điểm tốp đầu by Kuro_Neko
 * Submission ID: 18216
 * Language: Python 3
 * User: Kuro_Neko
 */

a,b=map(int,input().split())
A=list(map(float,input().split()))
A.sort(reverse=True)
s=0
for i in range (b):
    s+=A[i]
print("{:.2f}".format(s))

