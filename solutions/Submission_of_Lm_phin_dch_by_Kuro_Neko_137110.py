/**
 * Problem: Submission of Làm phiên dịch by Kuro_Neko
 * Submission ID: 137110
 * Language: Python 3
 * User: Kuro_Neko
 */

dc = dict()
while 2:
    try:
        n = input().split()
        if (n==""):
            break
        dc.update({n[1]:n[0]})
    except:
        break
while 2:
    try:
        n = input()
        if n=="":
            break
        if n in dc:
            print(dc[n])
        else:
            print("eh")
    except:
        break

