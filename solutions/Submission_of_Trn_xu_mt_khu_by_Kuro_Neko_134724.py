/**
 * Problem: Submission of Trộn xâu mật khẩu by Kuro_Neko
 * Submission ID: 134724
 * Language: Python 3
 * User: Kuro_Neko
 */

if __name__ == '__main__':
    a= input()
    b= input()
    if len(a)>=len(b):
        for i in range(len(b)):
            print(a[i],b[i],sep='',end='')
        print(a[len(b):])
    else:
        for i in range(len(a)):
            print(a[i],b[i],sep='',end='')
        print(b[len(a):])

