/**
 * Problem: Submission of Phỏng đoán Collatz by Kuro_Neko
 * Submission ID: 8206
 * Language: C++17
 * User: Kuro_Neko
 */

#include<bits/stdc++.h>
using namespace std;
int main(){
	int n,dem=0;
	cin>>n;
	while (n>1){
		if (n%2==0){
			n/=2;
			dem++;
		}
		else if (n%2!=0 and n>1){
			n=n*3+1;
			dem++;
		}
	}
	cout<<dem+1;
	return 0;
}

