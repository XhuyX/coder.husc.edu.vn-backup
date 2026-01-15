/**
 * Problem: Submission of Tính tổng lương công nhân by Kuro_Neko
 * Submission ID: 8208
 * Language: C++17
 * User: Kuro_Neko
 */

#include <bits/stdc++.h>
using namespace std;
int main(){
	long long s=0;
	while (2){
		int so;
		cin>>so;
		if (so==-1){
			break;
		}
		else{
			s+=so;
		}
	}
	cout<<s;
	return 0;
}

