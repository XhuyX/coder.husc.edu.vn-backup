/**
 * Problem: Submission of Tính tổng gần đúng by Kuro_Neko
 * Submission ID: 18378
 * Language: Python 3
 * User: Kuro_Neko
 */

n=float(input())
i=s=fac=1
while 2:

    fac*=i
    if ((n ** i) / fac)< 10**-9:
        break
    s += (n ** i) / fac
    i+=1
print ("{:.4f}".format(s))

