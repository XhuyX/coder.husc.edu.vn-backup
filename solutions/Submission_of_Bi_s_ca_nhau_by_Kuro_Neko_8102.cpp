/**
 * Problem: Submission of Bội số của nhau by Kuro_Neko
 * Submission ID: 8102
 * Language: C++20
 * User: Kuro_Neko
 */

#include <bits/stdc++.h>

using namespace std;
int main(){
	long long a,b;
	cin>>a>>b;
	if (a==0 or b==0 ){
		cout<<"Yes";
	}
	else if (a%b==0 or b%a==0){
		cout<<"Yes";
	}
	else{
		cout<<"No";
	}
	return 0;
}

