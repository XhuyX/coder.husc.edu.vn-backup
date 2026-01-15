/**
 * Problem: Submission of Sắp xếp dãy số by Kuro_Neko
 * Submission ID: 190745
 * Language: C++11
 * User: Kuro_Neko
 */

#include <bits/stdc++.h>
using namespace std;
void inserttionsort(int a[],int n){
	int i,j,key;
	for (i=1;i<n;i++){
		key = a[i];
		for (j=i-1;j>=0;j--){
			if (a[j]>key){
				a[j+1]=a[j];
			}
			else{
				break;
			}
		}
		if (i-1!=j) a[j+1]=key;
	}
}
int main(){
	int n;
	cin>>n;
	int a[n];
	for (int i=0;i<n;i++){
		cin>>a[i];
	}
	inserttionsort(a,n);
	for (int i=0;i<n;i++){
		cout<<a[i]<<" ";
	}
    return 0;
}

