/**
 * Problem: Submission of Công thức Heron by Kuro_Neko
 * Submission ID: 13741
 * Language: Python 3
 * User: Kuro_Neko
 */

a,b,c=map(float,input().split())
if a+b>c and a+c>b and b+c>a:
    p=(a+b+c)/2
    S=(p*(p-a)*(p-b)*(p-c))**0.5
    print('{:.4f}'.format(S))
else:
    print('No Solution')

