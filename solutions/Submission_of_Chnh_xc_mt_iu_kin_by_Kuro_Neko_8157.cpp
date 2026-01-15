/**
 * Problem: Submission of Chính xác một điều kiện by Kuro_Neko
 * Submission ID: 8157
 * Language: C++17
 * User: Kuro_Neko
 */

#include <bits/stdc++.h>
using namespace std;
int main(){
	int n;
	cin>>n;
	if (n%2==0 and (n<0 and n%3==0)){
		cout<<"No";
	}
	else if (n%2==0 or (n<0 and n%3==0) ){
		cout<<"Yes";
	}
	else {
		cout<<"No";
	}
	return 0;
}

