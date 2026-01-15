/**
 * Problem: Submission of Sắp xếp dãy số by Kuro_Neko
 * Submission ID: 190776
 * Language: C++11
 * User: Kuro_Neko
 */

#include <bits/stdc++.h>
using namespace std;
void qsort(int a[],int d, int c){
	if (d<c){
		int key = a[d],truoc = d+1,sau =c;
		while (2){
			while (truoc<=c and a[truoc]<key) truoc++;
			while (sau>=d and a[sau] > key) sau--;
			if (sau>truoc){
				swap(a[sau],a[truoc]);
				sau--;
				truoc++;
			}
			else break;
		}
		swap (a[sau],a[d]);
		qsort(a,d,sau-1);
		qsort(a,sau+1,c);
	}
}
int main(){
	int n;
	cin>>n;
	int a[n];
	for (int i=0;i<n;i++){
		cin>>a[i];
	}
	qsort(a,0,n-1);
	for (int i=0;i<n;i++){
		cout<<a[i]<<" ";
	}
    return 0;
}

