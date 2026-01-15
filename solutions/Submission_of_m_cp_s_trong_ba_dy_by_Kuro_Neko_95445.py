/**
 * Problem: Submission of Đếm cặp số trong ba dãy by Kuro_Neko
 * Submission ID: 95445
 * Language: Python 3
 * User: Kuro_Neko
 */

n = int(input())
a = list(map(int, input().split()))
b = list(map(int, input().split()))
c = list(map(int, input().split()))
count =0
dic = dict()
for i in range(1,n+1):
    dic[i]=0
for i in c:
    dic[b[i-1]]+=1
for i in range(n):
    count+=dic[a[i]]
print(count)

