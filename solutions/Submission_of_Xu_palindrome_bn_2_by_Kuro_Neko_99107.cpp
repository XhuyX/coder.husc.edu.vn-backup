/**
 * Problem: Submission of Xâu palindrome bản 2 by Kuro_Neko
 * Submission ID: 99107
 * Language: C++11
 * User: Kuro_Neko
 */

#include<bits/stdc++.h>
using namespace std;
int main(){
	ios_base::sync_with_stdio(false);
    cin.tie(0); cout.tie(0);
	int n;
	cin>>n;
	string s;
	
	
	while (n--){
		int a[26]={0};
		int size=1;
		cin>>s;
		for (int i=0;i<s.size();i++){
			++a[s[i]-'a'];
		}
		for (int i =0;i<26;i++){
			size+= a[i]/2 *2;
		}
		if (size< s.size()) cout<<size<<'\n';
		else cout<<s.size()<<'\n';
	}
}

