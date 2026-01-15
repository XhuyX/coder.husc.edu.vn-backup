/**
 * Problem: Submission of Giá trị kiểm tra by Kuro_Neko
 * Submission ID: 137740
 * Language: Python 3
 * User: Kuro_Neko
 */

asaka = True
Arr=tuple(('A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'))
while asaka:
    s=0
    n = input()
    if n=="#":
        break
    for i in range(len(n)):
        if n[i] in Arr:
            s+= (Arr.index(n[i])+1)*(i+1)
    print(s)

