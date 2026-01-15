/**
 * Problem: Submission of Bản đồ Festival Huế by Kuro_Neko
 * Submission ID: 142018
 * Language: C++11
 * User: Kuro_Neko
 */

#include <bits/stdc++.h>
using namespace std;
int main(){
	int n,m,x,y;
	cin>>n>>m;
	vector <int> a[2500];
	for (int i=0;i<m;++i){
		cin>>x>>y;
		a[x].push_back(y);
		a[y].push_back(x);
	}
	for (int i=1;i<=n;++i){
		if (a[i].size()==1){
			cout<<"NO";
			return 0;
		}
	}
	cout<<"YES";
	
}

