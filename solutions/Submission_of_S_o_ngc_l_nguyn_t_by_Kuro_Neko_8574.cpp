/**
 * Problem: Submission of Số đảo ngược là nguyên tố by Kuro_Neko
 * Submission ID: 8574
 * Language: C++14
 * User: Kuro_Neko
 */

#include <bits/stdc++.h>
using namespace std;
int nt(long long n){
	if (n<2){
		return 0;
	}
	for (long long i=2;i*i<=n;i++){
		if (n%i==0){
			return 0;
		}
	}
	return 1;
}
int check(long long n){
	long long s=0;
	while (n){
		s=s*10 +n%10;
		n/=10;
	}
	return nt(s);
}
int main(){
	long long n;
	cin>>n;
	while (n--){
		long long so;
		cin>>so;
		if (check(so)){
			cout<<"Yes\n";
		}
		else{
			cout<<"No\n";
		}
	}
	return 0;
}

