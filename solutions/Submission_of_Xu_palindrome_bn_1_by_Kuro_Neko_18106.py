/**
 * Problem: Submission of Xâu palindrome bản 1 by Kuro_Neko
 * Submission ID: 18106
 * Language: Python 3
 * User: Kuro_Neko
 */

while 2:
    try:
        s=input()
        s = s.lower()
        r = len(s) - 1
        l = 0
        while 2:
            if s[r].isalpha():
                break
            else:
                r-=1
        c = 1
        while l <= r:
            while 2:
                if s[l].isalpha():
                    break
                else:
                    l+=1
            while 2:
                if s[r].isalpha():
                    break
                else:
                    r-=1
            if s[l]!=s[r]:
                c=0
                break
            l += 1
            r -= 1
        if (c):
            print("Yes")
        else:
            print("No")
    except:
        break

