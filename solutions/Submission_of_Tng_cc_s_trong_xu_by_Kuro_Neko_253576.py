/**
 * Problem: Submission of Tổng các số trong xâu by Kuro_Neko
 * Submission ID: 253576
 * Language: Python 3
 * User: Kuro_Neko
 */

n = input().split()
s=0
dem =0
for x in n:
    if x.isdigit():
        dem+=1
        s+= int(x)
print(dem,s,sep='\n')

