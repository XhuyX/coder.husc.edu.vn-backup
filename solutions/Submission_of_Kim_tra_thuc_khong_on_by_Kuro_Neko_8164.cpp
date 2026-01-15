/**
 * Problem: Submission of Kiểm tra thuộc khoảng, đoạn by Kuro_Neko
 * Submission ID: 8164
 * Language: C++17
 * User: Kuro_Neko
 */

#include <bits/stdc++.h>

using namespace std;
long double x;
int main()
{
    cin>>x;
    if(x>=0&&x<=25)
    {
        cout<<"Interval [0,25]";

        return 0;
    }
    if(x>=25&&x<=50)
    {
        cout<<"Interval (25,50]";
        return 0;
    }
    if(x>=50&&x<=75)
    {
        cout<<"Interval (50,75]";
        return 0;
    }
    if(x>=75&&x<=100)
    {
        cout<<"Interval (75,100]";
        return 0;
    }
    else
        cout<<"Out of Intervals";
    return 0;
}

