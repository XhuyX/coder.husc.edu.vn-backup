/**
 * Problem: Submission of Xếp hạng điểm số by Kuro_Neko
 * Submission ID: 19582
 * Language: Python 3
 * User: Kuro_Neko
 */

n=int(input())
a=list(map(float,input().split()))
for x in a:
    if x>= 8.5:
        print("A",end=' ')
    elif x>=8:
        print("B+",end=' ')
    elif x>=7:
        print("B",end=' ')
    elif x>=6.5:
        print("C+",end=' ')
    elif x>=5.5:
        print("C",end=' ')
    elif x>=5:
        print("D+",end=' ')
    else:
        print ("D",end=' ')

