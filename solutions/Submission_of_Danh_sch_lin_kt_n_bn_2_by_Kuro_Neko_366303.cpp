/**
 * Problem: Submission of Danh sách liên kết đơn bản 2 by Kuro_Neko
 * Submission ID: 366303
 * Language: C++11
 * User: Kuro_Neko
 */

#include <bits/stdc++.h>
using namespace std;
struct Node{
	int data;
	Node * next;
};
typedef Node * node;
node makenode(int x){
	node tmp = new Node;
	tmp->next =NULL;
	tmp->data =x;
	return tmp;
}
void InsertLast(node& F, int x){
	if (F==NULL){
		F= makenode(x);
	}
	else{
		node tmp =F;
		for (;tmp->next!=NULL; tmp=tmp->next){}
		node p = makenode(x);
		tmp ->next= p;
	}
}
void InsertBeforeP(node& F, int x, int p){
	if (p<=1|| F==NULL){
		node q= makenode (x);
		q->next=F;
		F=q; return;
	}
	int vt =1;
	
	node tmp =F,q=makenode(x);
	for (;tmp->next!=NULL and vt<p-1;tmp=tmp->next  ){++vt;}
	if (tmp==NULL) F=q;
	else if (tmp->next==NULL){tmp->next=q;}
	else{
		q->next=tmp->next;
		tmp->next=q;
	}
	
}
void Delete(node &F, int p){
	if (p<=1){
		node q= F;
		F=F->next;
		delete q;
	}
	else{
		node tmp=F;
		int vt=1;
		for (;tmp->next!=NULL and vt+1<p; tmp=tmp->next){++vt;}
		if (tmp->next==NULL){}
		else{
			node q= tmp->next;
			tmp->next = q->next;
			delete q;
		}
	}
}
float Average(node F){
	if (F==NULL) return 0;
	float sum=0;
	int cnt=0;
	for (node a = F;a!=NULL;a=a->next){sum+=a->data;++cnt;}
	return sum /cnt;
}
int main(){
    ios::sync_with_stdio(false); // Tắt đồng bộ hóa với C-style streams
    cin.tie(nullptr); 
	cout<<fixed<<setprecision(4);
	node f= NULL;
	int n;
	cin>>n;
	while (n--){
		int num;
		cin>>num;
		InsertLast(f,num);
	}
	char c;
	string a= "hihi";
	while (a=="hihi"){
		cin>>c;
		if (c=='i'){
			int num, pos;
			cin>>num>>pos;
			InsertBeforeP(f,num,pos);
		}
		else if (c=='d'){
			int pos;
			cin>>pos;
			Delete(f,pos);
		}
		else if (c=='a'){
			cout<<Average(f)<<'\n';
		}
		else if (c=='0'){break;
		}
	}
	return 0;
}

