/**
 * Problem: Submission of Bài 1 - Không thể gấp đôi (NDOU) by Kuro_Neko
 * Submission ID: 280604
 * Language: C++11
 * User: Kuro_Neko
 */

#include<bits/stdc++.h>

using namespace std;



int main(void) {
    
    string s;
    cin>>s;
    long long cnt=0;
    for (int i=0;i<s.size();i++){
    	int arr[26]={0};
    	for (int j=i;j<s.size();j++){
    		if (arr[s[j]-'a']) break;
    		++cnt;
    		arr[s[j]-'a']=1;
		}
	}
	cout<<cnt;
    
    return 0;
}

