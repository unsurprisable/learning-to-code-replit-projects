#include <iostream>
#include <cmath>
#include <string>
using namespace std;


int main() {
    
string word;

cout << "\nWhat is your word?: ";
cin >> word;

const int nL = word.length();
int pos = word.length();
char flipped[nL];


for(int i = 0; i <= nL; i++) {

    pos -= 1; 
    flipped[i] = word[pos];

}

cout << "\nYour flipped word is: " << flipped << endl;

if (flipped == word)
    cout << "This IS a palindrome!\n";
else
    cout << "This is NOT a palindrome!\n";
}
