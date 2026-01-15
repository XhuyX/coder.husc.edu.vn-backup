/**
 * Problem: Submission of Nét chạm mặt đất by Kuro_Neko
 * Submission ID: 367410
 * Language: Python 3
 * User: Kuro_Neko
 */

from collections import Counter
if __name__ == '__main__':
    c= Counter(input())
    print(c['A']*2+ c['F'] +c['H']*2+ c['I'] +c['K']*2
          +c['M']*3 +c['N']*2 +c['P'] +c['R']*2+ c['T']+c['V']
          + c['W']*2 +c ['Y'])

