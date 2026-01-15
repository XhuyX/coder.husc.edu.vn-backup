/**
 * Problem: Submission of Xâu AZ by Kuro_Neko
 * Submission ID: 142718
 * Language: Python 3
 * User: Kuro_Neko
 */

n= input()
x=y=0
for i in range(len(n)):
    if n[i]=='A':
        x=i
        break
for i in range(len(n)-1,-1,-1):
    if n[i]=='Z':
        y=i
        break
print(y-x+1)

