/**
 * Problem: Submission of Thi cắm hoa by Kuro_Neko
 * Submission ID: 95422
 * Language: Python 3
 * User: Kuro_Neko
 */

a,b,c=map(int,input().split())
Set=set(map(int,input().split()))
x= list(map(int,input().split()))
for i in range(len(x)):
    if x[i]-1 in Set:
        Set.remove(x[i]-1)
    elif x[i]+1 in Set:
        Set.remove(x[i]+1)
print(len(Set))

