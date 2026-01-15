/**
 * Problem: Submission of Tài xỉu by Kuro_Neko
 * Submission ID: 139066
 * Language: C++11
 * User: Kuro_Neko
 */

#include <bits/stdc++.h>
#define frfr int
#define bruh cin
#define yeet cout
#define rn for
#define wre >>
#define yo ;
using namespace std yo

long long coin [5001],c[5001],f[5001][5001],a,b,maxx=0 yo 
frfr main() {
	frfr n,m yo 
	bruh wre n wre m yo 
	rn (frfr i=1 yo i<=n yo ++i){
		bruh wre coin[i] yo 
	}
	rn (frfr i=1 yo i<=m yo ++i){
		bruh wre a wre b yo 
		c[a]=b yo 
	}
	rn (frfr i=1 yo i<=n yo ++i){
		rn (frfr j=0 yo j<i yo ++j){
			f[i][0]= max (f[i][0],f[i-1][j]) yo 
			}
		rn (frfr j =1 yo j<=n yo ++j){
			f[i][j] = f[i-1][j-1]+ coin [i] + c[j] yo  
		}
	}
	rn (frfr i=0 yo i<=n yo ++i){
		maxx = max(maxx, f[n][i]) yo 
	}
	yeet<<maxx yo 
    return 0 yo 
}

