/**
 * Problem: Submission of Drone by Kuro_Neko
 * Submission ID: 253573
 * Language: C++11
 * User: Kuro_Neko
 */

#include <bits/stdc++.h>
using namespace std;
int arr[100005]={0};
int main(){
	long long n,m, so;
	cin>>n>>m;
	for (int i=0;i<n-1;i++){
		cin>>so;
		arr[so-m]=1;
	}
	for (int i=0;i<n;i++){
		if (arr[i]==0){
			cout<<m+i;
			break;
		}
	}
	return 0;
}

