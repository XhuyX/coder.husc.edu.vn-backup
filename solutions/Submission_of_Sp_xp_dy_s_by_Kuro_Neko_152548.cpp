/**
 * Problem: Submission of Sắp xếp dãy số by Kuro_Neko
 * Submission ID: 152548
 * Language: C++11
 * User: Kuro_Neko
 */

#include <bits/stdc++.h>
using namespace std;
// heap sort
long long a[500000];
long long n;
void vundinh(long long a[], long long k, long long n){
	long long i = 2*k+1,key = a[k];
	while (i<n ){
		if (i+1<n and a[i]<a[i+1]) i+=1;
		
		if (a[i]>key){
			a[(i-1)/2]=a[i];
			
			i= i*2+1;
			if (i>=n){
				a[(i-1)/2]=key;
				return;
			}
		}
		else{
			a[(i-1)/2]=key;
			return;
		}
		
	}
}
void heapsort(long long a[],long long n){
	for (long long i = (n/2 )-1;i>=0;--i){
		vundinh(a,i,n-1);
	}
//	swap (a[0],a[n-1]);
	for (long long i=n-1;i>=0;--i){
		swap(a[0],a[i]);
		vundinh(a,0,i);
		
	}
}

int main() {
	
	cin>>n;
	
	for (long long i=0;i<n;++i){
		cin>>a[i];
	}
	if (n<=100){
		sort (a,a+n);
	}
	else heapsort(a,n);
	for (long long i=0;i<n;++i){
		cout<<a[i]<<" ";
	}
	return 0;
}

