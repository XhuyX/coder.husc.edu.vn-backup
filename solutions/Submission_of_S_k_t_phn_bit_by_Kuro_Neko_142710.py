/**
 * Problem: Submission of Số ký tự phân biệt by Kuro_Neko
 * Submission ID: 142710
 * Language: Python 3
 * User: Kuro_Neko
 */

n= input().lower()
cnt=0
st= set()
for x in n:
    if x.isalpha():
        st.add(x)
print(len(st))

