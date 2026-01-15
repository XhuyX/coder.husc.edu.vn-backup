/**
 * Problem: Submission of Giá trị trung bình và trung vị by Kuro_Neko
 * Submission ID: 18339
 * Language: Python 3
 * User: Kuro_Neko
 */

n=int(input())
a=list(map(int,input().split()))
print("{:.6f}".format(sum(a)/n))
a.sort()
if n%2==1:
    print("{:.6f}".format(a[n//2]))
else:
    print("{:.6f}".format((a[n//2]+ a[n//2-1])/2))

