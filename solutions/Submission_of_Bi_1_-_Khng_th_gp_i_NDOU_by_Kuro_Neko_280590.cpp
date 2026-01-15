/**
 * Problem: Submission of Bài 1 - Không thể gấp đôi (NDOU) by Kuro_Neko
 * Submission ID: 280590
 * Language: C++11
 * User: Kuro_Neko
 */

#include<bits/stdc++.h>

using namespace std;

char s[10001000];
int n;
bool mark[256];


int main(void) {
    scanf("%s", s + 1);

    n = strlen(s + 1);

    long long res = 0;
    int j = 0;
    for(int i= 1;i<= n;i++) {
        while (j < n && !mark[s[j + 1]]) mark[s[++j]] = true;
        res += j - i + 1;
        mark[s[i]] = false;
    }

    cout << res << endl;
    
    return 0;
}

