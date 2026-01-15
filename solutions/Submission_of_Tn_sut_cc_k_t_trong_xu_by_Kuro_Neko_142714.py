/**
 * Problem: Submission of Tần suất các ký tự trong xâu by Kuro_Neko
 * Submission ID: 142714
 * Language: Python 3
 * User: Kuro_Neko
 */

n= input()
D= dict({})
for x in n:
    if x.isalnum():
        if x in D:
            D[x]+=1
        else:
            D[x]=1
for x in sorted(D):
    print(x,D[x])

