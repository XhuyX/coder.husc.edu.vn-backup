/**
 * Problem: Submission of Phần thưởng học sinh giỏi by Kuro_Neko
 * Submission ID: 100446
 * Language: C++11
 * User: Kuro_Neko
 */

#include<bits/stdc++.h>
using namespace std;
int main(){
	ios_base::sync_with_stdio(false);
    cin.tie(NULL);
	int n,k;
	cin>>n>>k;
	pair <int,int> a[n];
	for (int i=0;i<n;++i) cin>>a[i].first>>a[i].second;
	int b[k];
	for (int i =0;i<k;++i) cin>>b[i];
	sort(a,a+n);
	sort (b,b+k);
	long long ans=0;
	priority_queue <int> q;
	for (int i=0,j=0;i<k;++i){
		for (;j<n and a[j].first <= b[i];++j){
			q.push(a[j].second);
		}
		if (!q.empty()){
			ans += q.top();
			q.pop();
		}
	}
	cout<<ans;
}

