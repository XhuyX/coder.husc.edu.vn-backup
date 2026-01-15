/**
 * Problem: Submission of Liệt kê số siêu may mắn by Kuro_Neko
 * Submission ID: 18226
 * Language: Python 3
 * User: Kuro_Neko
 */

n=int(input())
a=set({4,7,16, 28, 44, 47, 49, 64, 74,77})
b=list(map(int,input().split()))
dem=0
for x in b:
    if x in a:
        dem+=1
print(dem)

