/**
 * Problem: Submission of Chữ số cuối cùng by Kuro_Neko
 * Submission ID: 279374
 * Language: C++11
 * User: Kuro_Neko
 */

#include <bits/stdc++.h>
using namespace std;

const int mod = 1e9;

long long power(long long a, long long b)
{
    long long result = 1;
    while (b) {
        if (b & 1)
            result = (result * a) % mod;
        a = (a * a) % mod;
        b >>= 1;
    }
    return result;
}
int main(){
	long long a,b;
	cin>>a>>b;
	cout<<power(a,b)%10;
	return 0;
}

