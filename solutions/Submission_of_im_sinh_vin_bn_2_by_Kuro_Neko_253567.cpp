/**
 * Problem: Submission of Điểm sinh viên bản 2 by Kuro_Neko
 * Submission ID: 253567
 * Language: C++11
 * User: Kuro_Neko
 */

#include <bits/stdc++.h>
using namespace std;
struct date{
    int day;
    int month;
    int year;
    void input(){
    	cin>>day>>month>>year;
	}
	void output(){
		cout<<day<<"/"<<month<<"/"<<year;
	}
};
struct student{
    int id;
    string name;
    date birthday;
    double mark;
    void input(){
    	cin>>id;
    	cin.ignore();
    	getline(cin,name);
    	birthday.input();
    	cin>>mark;
	}
	void output(){
		cout<<id<<", "<<name<<", ";
		birthday.output();
		cout<<", "<<mark<<"\n";
	}
	string getname(){
		stringstream ss(name);
		string tmp;
		while (ss>>tmp){
			
		}
		return tmp;
	}
} ;
int main(){
	int n;
	cin>>n;
	student a[n];
	for (int i=0;i<n;i++){
		a[i].input();
	}
	for (int i=0;i<n;i++){
		if (a[i].mark>=5) a[i].output();
	}
	cout<<"**********\n";
	for (int i=0;i<n;i++){
		if (a[i].birthday.year==2003) a[i].output();
	}
	cout<<"**********\n";
	for (int i=0;i<n;i++){
		if (a[i].getname()=="Tuan") a[i].output();
	}
	return 0;
}

