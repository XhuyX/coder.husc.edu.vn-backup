/**
 * Problem: Submission of Mã hóa URL by Kuro_Neko
 * Submission ID: 137744
 * Language: Python 3
 * User: Kuro_Neko
 */

asaka = True
dic = dict({' ': '%20','!':'%21','$':'%24','%':'%25','(':'%28',')':'%29','*':'%2a'})
for _ in range(int(input())):
    n =input()
    print("Case #" + str(_+1)+": ",end='')
    for x in n:
        if x in dic:
            print(dic[x],end='')
        else:
            print(x,end='')
    print()

