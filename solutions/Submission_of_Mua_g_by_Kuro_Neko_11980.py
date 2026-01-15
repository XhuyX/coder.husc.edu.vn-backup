/**
 * Problem: Submission of Mua gỗ by Kuro_Neko
 * Submission ID: 11980
 * Language: Python 3
 * User: Kuro_Neko
 */

for i in range (int(input())):
    a=list(map(int,input().split()))
    a.sort()
    print(a[0],a[0]+(a[-2]-a[-3]),a[-2]-(a[0]+(a[-2]-a[-3])))

