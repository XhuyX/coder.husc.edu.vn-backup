/**
 * Problem: Submission of Đếm số bít 1 by Kuro_Neko
 * Submission ID: 87262
 * Language: Python 3
 * User: Kuro_Neko
 */

def count_set_bits(n):
    count = 0
    x = 1
    while x <= n:
        count += (n // (x * 2)) * x + min(max(n % (x * 2) - x + 1, 0), x)
        x *= 2
    return count

n = int(input())
result = count_set_bits(n)
print(result)

