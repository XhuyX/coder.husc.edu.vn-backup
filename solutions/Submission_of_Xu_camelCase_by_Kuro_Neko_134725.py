/**
 * Problem: Submission of Xâu camelCase by Kuro_Neko
 * Submission ID: 134725
 * Language: Python 3
 * User: Kuro_Neko
 */

from sys import stdin
if __name__ == '__main__':
    for s in stdin:
        c=1
        for x in s:
            if x.isupper():
                c+=1
        print(c)

