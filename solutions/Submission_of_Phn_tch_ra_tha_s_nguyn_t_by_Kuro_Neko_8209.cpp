/**
 * Problem: Submission of Phân tích ra thừa số nguyên tố by Kuro_Neko
 * Submission ID: 8209
 * Language: C++17
 * User: Kuro_Neko
 */

#include <bits/stdc++.h>
using namespace std;
int main(){
	int n;
	cin>>n;
	for (int i=2;i*i<=n;i++){
		if (n%i==0){
			cout<<i<<" ";
			n/=i;
			while(n%i==0){
				cout<<i<<" ";
				n/=i;
			}
		}
	}
	if (n>1){
		cout<<n;
	}
	return 0;
}

