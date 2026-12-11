#include<bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool canMakeSubsequence(string s, string t) {
        int i = 0;
        if(s.length() > t.length()) return false;

        for(char ch: t){
            if(s[i] == ch){
                i++;
            }
        }
        
        if(i == s.length()) return true;
    
        int j = 0, replacements = 0;
        i = 0;

        while(j < t.length()){
            if(replacements > 1) break;
            if(s[i] == t[j]){
                i++; j++;
                if(j == t.length() && i < s.length()) return false;
            }
            else if(i+1 < s.length() && j+1 < t.length() && s[i+1] == t[j+1]){
                i++; j++;
                replacements++;
            }
            else{
                j++;
            }
        }

        if(i < s.length() && t[j-1] != s[i]){
            replacements++;
            i++;
        }
        if(i == s.length() && replacements <= 1) return true;
        return false;
    }
};