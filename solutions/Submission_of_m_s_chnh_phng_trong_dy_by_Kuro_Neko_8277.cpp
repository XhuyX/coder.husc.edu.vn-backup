/**
 * Problem: Submission of Đếm số chính phương trong dãy by Kuro_Neko
 * Submission ID: 8277
 * Language: C++17
 * User: Kuro_Neko
 */

#include <bits/stdc++.h>
using namespace std;
int main(){
	int n,dem=0;
	cin>>n;
	while(n--){
		int so;
		cin>>so;
		if (sqrt(so)==int(sqrt(so))){
			dem++;
		}
	}
	cout<<dem;
	return 0;
}

