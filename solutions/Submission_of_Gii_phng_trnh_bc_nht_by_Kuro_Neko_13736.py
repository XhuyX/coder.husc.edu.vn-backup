/**
 * Problem: Submission of Giải phương trình bậc nhất by Kuro_Neko
 * Submission ID: 13736
 * Language: Python 3
 * User: Kuro_Neko
 */

a,b=map(int,input().split())
if a==b==0:
    print("Many Solutions")
elif a==0 and b!=0:
    print("No Solution")
else:
    s=-b/a
    print("{:.2f}".format(s))

