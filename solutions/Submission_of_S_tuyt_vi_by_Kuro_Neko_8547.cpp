/**
 * Problem: Submission of Số tuyệt vời by Kuro_Neko
 * Submission ID: 8547
 * Language: C++14
 * User: Kuro_Neko
 */

#include <bits/stdc++.h>
using namespace std;
int check(int n){
	if (n%2==0){
		return 0;
	}
	vector <int> ve;
	while (n){
		ve.push_back(n%2);
		n=n/2;
	}
	int l=0;
	int r=ve.size()-1;
	while (l<=r){
		if (ve[l]!= ve[r]){
			return 0;
		}
		l++;
		r--;
	}
	return 1;
}
int main(){
	int n;
	cin>>n;
	if (check(n)){
		cout<<"YES";
	}
	else{
		cout<<"NO";
	}
	return 0;
}

