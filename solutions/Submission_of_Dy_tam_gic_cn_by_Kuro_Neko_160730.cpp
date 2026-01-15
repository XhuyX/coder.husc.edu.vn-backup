/**
 * Problem: Submission of Dãy tam giác cân by Kuro_Neko
 * Submission ID: 160730
 * Language: C++11
 * User: Kuro_Neko
 */

#include <bits/stdc++.h>
using namespace std;

int main(){
	int n;
	cin>>n;
	int a[n];
	for (int i=0;i<n;++i){
		cin>>a[i];
	}
	if (n%2==0 or a[0]!=1 ){
		cout<<"no";
	}
	else{
		bool check = false;
		for (int i=1;i<n/2+1;++i){
			if (a[i]!=a[i-1]+1){
				check = true;
				break;
			}
			if (a[i-1]!=a[n-i]){
				check = true;
				break;
			}
		}
		if (check ){
			cout<<"no";
		}
		else{
			cout<<"yes";
		}
	}
	
	return 0;
}

