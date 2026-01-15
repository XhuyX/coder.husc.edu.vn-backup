/**
 * Problem: Submission of Danh sách liên kết đơn bản 1 by Kuro_Neko
 * Submission ID: 253558
 * Language: C++11
 * User: Kuro_Neko
 */

#include <bits/stdc++.h>
using namespace std;
struct Node{
	string name;
	int x;
	Node *next;
	
};
typedef Node *node;
node first=NULL,last=NULL;

node makenode(string name,int x){
	node tmp= new Node;
	tmp->name=name;
	tmp->x=x;
	tmp->next=NULL;
	return tmp;
}
void InsertFirst( node& first,node &last,string vname, int vmark){
	node tmp= makenode(vname,vmark);
	if (first ==NULL){
		first = tmp;
		first->next=last;
		last=tmp;
	}
	else{
		tmp->next=first;
		first=tmp;
	}
}
void InsertLast( node& first,node &last,string vname, int vmark){
	node tmp= makenode(vname,vmark);
	if (first ==NULL){
		first = tmp;
		first->next=last;
		last=tmp;
	}
	else{
		last->next=tmp;
		last=tmp;
	}
}
int Count( node head, int vmark){
	int dem=0;
	node p= head;
	while(p!=NULL){
		if (p->x>=vmark) dem++;
		p=p->next;
	}
	return dem;
}
int main(){
	string s,name;
	int d;

	while (cin>>s){
		if (s=="fin") break;
		else if (s=="insL"){
			cin>>name>>d;
			InsertLast( first,last,name, d);
		}
		else if (s=="insF"){
			cin>>name>>d;
			InsertFirst (first,last,name, d);
		}
		else if (s=="count"){
			cin>>d;
			cout<<Count (first,d)<<"\n";
		}
	}
	
}

