/**
 * Problem: Submission of Chuyển hàng rào gỗ by Kuro_Neko
 * Submission ID: 12015
 * Language: Python 3
 * User: Kuro_Neko
 */

for i in range (int(input())):
    n=int(input())
    a=list(map(int,input().split()))
    a.sort()
    b=list(map(int,input().split()))
    b.sort()
    segment_fault =2
    for i in range (n):
        if a[i]>b[i]:
            segment_fault = 0
            break
    if (segment_fault):
        print("Yes")
    else:
        print("No")

