/**
 * Problem: Submission of Hàm băm by Kuro_Neko
 * Submission ID: 117137
 * Language: C++11
 * User: Kuro_Neko
 */

#include <bits/stdc++.h>
using namespace std;
int cnt[33554432];
int n,k,m,pow33 =1;
long long res=0;
void indef(){
	#ifndef ONLINE_JUDGE
		freopen("../test/input.txt", "r", stdin);
	    freopen("../test/output.txt", "w", stdout);
	#endif
}
void dfs(int curr, int dep,bool tp){
	if (dep==0){
		if (tp) res+= cnt[curr];
		else cnt[curr]++;
	}
	else{
		for (int i=1;i<=26;i++){
			if (tp) dfs(1ll * (curr^i)*pow33%(1<<m),dep-1,tp );
			else dfs(((curr*33)^i)%(1<<m),dep-1,tp);
		}
	}
}
int main(){
	indef();
	cin>>n>>k>>m;
	for (int i=1;i <( 1<<(m-1));i++){
		pow33= pow33 *33%(1<<m);
	}
	dfs(0,n/2,0);
	dfs(k,n-n/2,1);
	cout<<res;
}

