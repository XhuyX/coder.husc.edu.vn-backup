/**
 * Problem: Submission of Thống kê nguyên âm by Kuro_Neko
 * Submission ID: 134706
 * Language: Python 3
 * User: Kuro_Neko
 */

from sys import stdin
if __name__ == '__main__':

    for s in stdin:
        if s=="":
            break
        c=0
        for x in s.lower():
            if x in 'aiueoy':
                c+=1
        print(c)

