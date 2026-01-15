/**
 * Problem: Submission of Tạo email by Kuro_Neko
 * Submission ID: 168659
 * Language: Python 3
 * User: Kuro_Neko
 */

n= input().lower().split()
s=''
for i in range(len(n)-1):
    s+=n[i][0]
print(s+n[-1]+"@husc.edu.vn")

