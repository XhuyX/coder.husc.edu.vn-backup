/**
 * Problem: Submission of Tích số lớn nhất by Kuro_Neko
 * Submission ID: 139062
 * Language: C++11
 * User: Kuro_Neko
 */

#include <bits/stdc++.h>
using namespace std;
int main(){
	cout << fixed << setprecision(6);
	long long a,b,c,s;
	cin>>a>>b>>c>>s;
	long long sum = a+b+c;
	
	if (sum){
		cout << s * (double) a / sum << ' ' << s * (double)b / sum << ' ' << s * (double)c / sum;
	}
	 else {
        cout << 0.0 << ' ' << 0.0 << ' ' << 0.0;
    }
	return 0;
}

