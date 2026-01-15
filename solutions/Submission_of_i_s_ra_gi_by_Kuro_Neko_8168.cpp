/**
 * Problem: Submission of Đổi số ra giờ by Kuro_Neko
 * Submission ID: 8168
 * Language: C++17
 * User: Kuro_Neko
 */

#include <bits/stdc++.h>
using namespace std;
int main(){
	int n,gio,phut;
	cin>>n;
	gio=n/3600;
	n=n-gio *3600;
	phut=n/60;
	n=n-phut*60;
	
	if (gio==0){
		cout<<"00:";
	}
	else{
		if (gio<10){
		cout<<"0";
	}
		cout<<gio;
	cout<<":";
	}
	if (phut==0){
		cout<<"00:";
	}
	else {
		if (phut<10){
		cout<<"0";
	}
	cout<<phut;
	cout<<":";
	}
	if (n==0){
		cout<<"00";
	}
	else {
		if (n<10){
		cout<<"0";
	}
		cout<<n;
	}
	return 0;
}

