/**
 * Problem: Submission of APOWB by Kuro_Neko
 * Submission ID: 149350
 * Language: Python 3
 * User: Kuro_Neko
 */

base= 998244353
def bin(a,b):
    if b==0:
        return 1
    x = bin(a,b//2)
    x*=x
    if b%2==1:
        return (x*a)%base
    else:
        return x%base
if __name__ == '__main__':
    for _ in range(int(input())):
        a,b= map(int,input().split())
        print(bin(a,b))

