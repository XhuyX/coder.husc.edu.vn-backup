/**
 * Problem: Submission of Thao tác trên mảng by Kuro_Neko
 * Submission ID: 280998
 * Language: C++11
 * User: Kuro_Neko
 */

#include<bits/stdc++.h>

using namespace std;



int main() {
    
    long long n,k,max=0,num;
    cin>>n>>k;
    long long s=0;
    while (n--){
    	cin>>num;
    	s+=num;
    	if (num>max){
    		max=num;
		}
	}
	s-=max;
    while (k--){
    	max*=2;	
	}
	cout<<s+max;
    return 0;
}

