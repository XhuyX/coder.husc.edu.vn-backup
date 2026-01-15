/**
 * Problem: Submission of Đổi số hệ 10 sang hệ 16 by Kuro_Neko
 * Submission ID: 8205
 * Language: C++20
 * User: Kuro_Neko
 */

#include <bits/stdc++.h>
using namespace std;
int main(){
	int n;
	cin>>n;
	vector <int> v;
	while (n){
		int r=n%16;
		v.push_back(r);
		n/=16;
	}
	for (int i=v.size()-1;i>=0;i--){
		if (v[i]==10){
			cout<<"A";
		}
		else if (v[i]==11){
			cout<<"B";
		}
		else if (v[i]==12){
			cout<<"C";
		}
		else if (v[i]==13){
			cout<<"D";
		}
		else if (v[i]==14){
			cout<<"E";
		}
		else if (v[i]==15){
			cout<<"F";
		}
		else {
			cout<<v[i];
		}
	}
	return 0;
}

