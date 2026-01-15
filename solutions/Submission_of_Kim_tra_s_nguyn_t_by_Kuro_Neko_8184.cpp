/**
 * Problem: Submission of Kiểm tra số nguyên tố by Kuro_Neko
 * Submission ID: 8184
 * Language: C++17
 * User: Kuro_Neko
 */

#include <bits/stdc++.h>
using namespace std;
int check(int n){
	if (n<2){
		return 0;
	}
	for (int i=2;i*i<=n;i++){
		if (n%i==0){
			return 0;
		}
	}
	return 1;
}
int main(){
	int n;
	cin>>n;
	if (check(n)){
		cout<<"Yes";
	}
	else{
		cout<<"No";
	}
	return 0;
}

