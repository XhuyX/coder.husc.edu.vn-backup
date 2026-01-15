/**
 * Problem: Submission of Bi học đếm by Kuro_Neko
 * Submission ID: 160752
 * Language: C++11
 * User: Kuro_Neko
 */

#include <bits/stdc++.h>
using namespace std;

int main(){
    ios_base::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	int n,num;
	cin>>n;
	string tmp;
	bool check=false;
	for (int i=1;i<=n;++i){
		cin>>tmp;
		if (tmp!="mumble"){
			num = stoi(tmp);
			if (num!=i){
				check= true;
			}
		}
	}
	if (check){
		cout<<"something is fishy";
	}
	else{
		cout<<"makes sense";
	}
	return 0;
}

