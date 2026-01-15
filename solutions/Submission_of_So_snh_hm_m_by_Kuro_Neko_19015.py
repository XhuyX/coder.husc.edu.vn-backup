/**
 * Problem: Submission of So sánh hàm mũ by Kuro_Neko
 * Submission ID: 19015
 * Language: Python 3
 * User: Kuro_Neko
 */

a,b,n=map(int,input().split())
if a==b:
    print("=")
elif n%2==0:
    if a==-b:
        print("=")
    elif abs(a)>abs(b):
        print(">")
    else:
        print("<")
else:
    if a>b:
        print(">")
    else:
        print("<")

