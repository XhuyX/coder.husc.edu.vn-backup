/**
 * Problem: Submission of Sinh test by Kuro_Neko
 * Submission ID: 117026
 * Language: Python 3
 * User: Kuro_Neko
 */

n = int(input())
a = list(map(int, input().split()))
sums = {}

for i in range(n):
    temp = []
    for key in sums:
        temp.append(key + a[i])
    temp.append(a[i])

    for val in temp:
        sums[val] = val

print(len(sums))
print(*sorted(sums.keys()))

