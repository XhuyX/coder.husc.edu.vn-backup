/**
 * Problem: Submission of Xâu palindrome bản 4 by Kuro_Neko
 * Submission ID: 111748
 * Language: Python 3
 * User: Kuro_Neko
 */

cnt=0
n= input()
for i in range(len(n)//2):
    if n[i]!=n[len(n)-1-i]:
        cnt+=1
print(cnt)

