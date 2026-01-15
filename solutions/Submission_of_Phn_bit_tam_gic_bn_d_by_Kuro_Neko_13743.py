/**
 * Problem: Submission of Phân biệt tam giác bản dễ by Kuro_Neko
 * Submission ID: 13743
 * Language: Python 3
 * User: Kuro_Neko
 */

a,b,c=map(int,input().split())
if a==b and a==c and b==c:
    print('Tam giac deu')
elif a==b or a==c or b==c:
    print('Tam giac can')
else:
    print('Tam giac thuong')

