/**
 * Problem: Submission of Kiểm tra số nguyên tố by Kuro_Neko
 * Submission ID: 35307
 * Language: Python 3
 * User: Kuro_Neko
 */

#10 trang 106
def nt (n):
    if n<=1:
        return 0
    if n<=3:
        return 1
    if n%2==0 or n%3==0:
        return 0
    for i in range(5, int(n**0.5)+1,6):
        if n%i==0 or n%(i+2)==0:
            return 0
    return 1
if nt(int(input())):
    print("Yes")
else:
    print("No")

