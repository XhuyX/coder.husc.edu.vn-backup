/**
 * Problem: Submission of Mã hóa xoay vòng by Kuro_Neko
 * Submission ID: 142732
 * Language: Python 3
 * User: Kuro_Neko
 */

t,k= map(int,input().split())
s="ABCDEFGHIJKLMNOPQRSTUVWXYZABCDEFGHIJKLMNOPQRSTUVWXYZ"
for i in range(t):
    n = input()
    for x in n:
        if x.isalpha():
            print(s[s.index(x)+k],end='')
        else:
            print(x,end='')
    print()

