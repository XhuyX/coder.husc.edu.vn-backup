/**
 * Problem: Submission of Số đối xứng by Kuro_Neko
 * Submission ID: 8179
 * Language: C++17
 * User: Kuro_Neko
 */

#include <bits/stdc++.h>
using namespace std;
int check(string n){
	int l=0,r=n.size()-1;
	while(l<=r){
		if (n[l]!=n[r]){
			return 0;
		}
		l++;r--;
	}
	return 1;
}
int main(){
	string s;
	cin>>s;
	if (check(s)){
		cout<<"Yes";
	}
	else{
		cout<<"No";
	}
	return 0;
}

