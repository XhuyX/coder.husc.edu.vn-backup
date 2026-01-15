/**
 * Problem: Submission of Gà và chó by Kuro_Neko
 * Submission ID: 17326
 * Language: Python 3
 * User: Kuro_Neko
 */

x,y=map(int,input().split())
ga = (4*x-y)//2
cho =(y-2*x)//2
if ga+cho==x and ga>0 and cho>0:
    print("Ga =",ga)
    print("Cho =",cho)
else:
    print(-1)

