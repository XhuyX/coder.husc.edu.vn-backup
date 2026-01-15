/**
 * Problem: Submission of Đếm và liệt kê ước số by Kuro_Neko
 * Submission ID: 8176
 * Language: C++17
 * User: Kuro_Neko
 */

#include <bits/stdc++.h>
using namespace std;
int main(){
	int n;
	cin>>n;
	int dem=0;
	vector <int> a;
	vector <int> b;
	for (int i=1;i*i<=n;i++){
		if (n%i==0){
			dem++;
			a.push_back(i);
			if (n/i!=i){
				dem++;
				b.push_back(n/i);
			}
		}
	}
	cout <<dem<<"\n";
	for (int i=0;i<a.size();i++){
		cout<<a[i]<<" ";
	}
	for (int j=b.size()-1;j>=0;j--){
		cout<<b[j]<<" ";
	}
	return 0;
}

