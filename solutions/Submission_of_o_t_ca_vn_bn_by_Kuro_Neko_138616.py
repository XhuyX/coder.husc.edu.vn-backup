/**
 * Problem: Submission of Đảo từ của văn bản by Kuro_Neko
 * Submission ID: 138616
 * Language: Python 3
 * User: Kuro_Neko
 */

if __name__ == '__main__':
    A=[]
    while 2:
        try:
            s= input()

            if s=='':
                break
            A.append(s.split())
        except:
            break
    n= len(A)-1
    for i in range(n,-1,-1):
        m = len(A[i])-1
        for j in range(m,-1,-1):
            for x in A[i][j]:
                if x.isalnum():
                    print(x,end='')
            print(' ',end='')
        print()

