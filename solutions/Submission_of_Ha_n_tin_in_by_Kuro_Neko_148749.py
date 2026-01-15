/**
 * Problem: Submission of Hóa đơn tiền điện by Kuro_Neko
 * Submission ID: 148749
 * Language: Python 3
 * User: Kuro_Neko
 */

n = input()
s=['-', '_', ';', '.', ',', '/', '|']
for x in s:
	n=n.replace(x, " ")
n=n.split()
print(abs(int(n[-1])-int(n[-2]))*1200)

