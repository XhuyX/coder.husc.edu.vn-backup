/**
 * Problem: Submission of Phân biệt tam giác bản khó by Kuro_Neko
 * Submission ID: 14913
 * Language: Python 3
 * User: Kuro_Neko
 */

a,b,c = map(float,input().split())
a=int(a*(10**9))/(10**9)
b=int(b*(10**9))/(10**9)
c=int(c*(10**9))/(10**9)
if a == b!=c or a==c!=b or b==c!=a:
    print("Tam giac can")
elif a==b==c:
    print("Tam giac deu")
else:
    print("Tam giac thuong")

