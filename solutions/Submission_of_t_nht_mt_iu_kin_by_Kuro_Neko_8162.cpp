/**
 * Problem: Submission of Ít nhất một điều kiện by Kuro_Neko
 * Submission ID: 8162
 * Language: C++17
 * User: Kuro_Neko
 */

#include <bits/stdc++.h>
using namespace std;
int check(int n){
	int dem=0;
	if (n<0){
		n=n*(-1);
	}
	while (n){
		dem++;
		n/=10;
	}
	return dem==3;
}
int main(){
	int n;
	cin>>n;
	if (n%2!=0 or (n>0 and check(n))){
		cout<<"YES";
	}
	else {
		cout<<"NO";
	}
	return 0;
}

