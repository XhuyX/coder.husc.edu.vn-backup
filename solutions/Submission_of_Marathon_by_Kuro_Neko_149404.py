/**
 * Problem: Submission of Marathon by Kuro_Neko
 * Submission ID: 149404
 * Language: Python 3
 * User: Kuro_Neko
 */

if __name__ == '__main__':
    a,b,c,d,e,f,x = map(int,input().split())
    cycle1=  x//(a+c)
    m1= (cycle1*b*a)
    y = x%(a+c)
    m1 += min(y,a)*b
    cycle2 = x//(d+f)
    m2 = cycle2*d*e
    y = x % (d + f)
    m2 += min(y,d)*e
    if m1>m2:
        print("Alice",m1-m2)
    elif m1==m2:
        print("Draw 0")
    else:
        print("Bob",m2-m1)

