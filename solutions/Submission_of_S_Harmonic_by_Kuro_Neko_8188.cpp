/**
 * Problem: Submission of Số Harmonic by Kuro_Neko
 * Submission ID: 8188
 * Language: C++20
 * User: Kuro_Neko
 */

#include <bits/stdc++.h>
using namespace std;
int main(){
	double n,s=0;
	cin>>n;
	cout<<fixed<<setprecision(6);
	while (n>=1){
		s+= 1/n;
		n--;
	}
	cout<<s;
	return 0;
}

