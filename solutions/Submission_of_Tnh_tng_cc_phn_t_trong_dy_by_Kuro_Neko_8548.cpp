/**
 * Problem: Submission of Tính tổng các phần tử trong dãy by Kuro_Neko
 * Submission ID: 8548
 * Language: C++17
 * User: Kuro_Neko
 */

#include <bits/stdc++.h>
using namespace std;

int main(){
	int n;
	cin>>n;
	long long s=0;
	while (n--){
		int so;
		cin>>so;
		s+=so;
	}
	cout<<s;
	return 0;
}

