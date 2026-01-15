/**
 * Problem: Submission of Xóa ký tự by Kuro_Neko
 * Submission ID: 103270
 * Language: C++11
 * User: Kuro_Neko
 */

#include <bits/stdc++.h>
using namespace std;
bool kt(string s){
    for(int i = 0; i < s.size()/2;++i){
        if(s[i] != s[s.size()-i-1]) 
			return false;
    }
    return true;
}
int main(){
	ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    string s;
    int n,k;
    cin >> n >> k;
    cin >> s;
    for(int i = 0 ; i <= k;++i){
        if(kt(s.substr(i,n-k))){
            cout << s.substr(i,n-k);
			return 0;
        }
    }
    cout << "No";
}

