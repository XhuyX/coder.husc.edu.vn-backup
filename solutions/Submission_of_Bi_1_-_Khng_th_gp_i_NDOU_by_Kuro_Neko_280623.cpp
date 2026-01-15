/**
 * Problem: Submission of Bài 1 - Không thể gấp đôi (NDOU) by Kuro_Neko
 * Submission ID: 280623
 * Language: C++11
 * User: Kuro_Neko
 */

#include<bits/stdc++.h>

using namespace std;



int main() {
    ios_base::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);
    string s;
    cin>>s;
    
    long long cnt=0;
    for (int i=0;i<s.size();i++){
    	bool arr[26]={false};
    	for (int j=i;j<=i+25 and j<s.size();j++){
    		if (arr[s[j]-'a']) break;
    		++cnt;
    		arr[s[j]-'a']=true;
		}
	}
	cout<<cnt;
    
    return 0;
}

