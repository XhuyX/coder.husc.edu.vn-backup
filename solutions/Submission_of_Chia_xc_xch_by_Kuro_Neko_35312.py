/**
 * Problem: Submission of Chia xúc xích by Kuro_Neko
 * Submission ID: 35312
 * Language: Python 3
 * User: Kuro_Neko
 */

def euclidean_gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

a,b=map(int,input().split())
print(b-euclidean_gcd(a,b))

