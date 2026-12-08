#include <iostream>
using namespace std;

int numint, integer;

int main() {

  cout << "How many integers do you want to use?: ";
  cin >> numint;

  int list[2];

  cout << "\nEnter value #1: ";
  cin >> list[0];

  cout << "\nEnter value #2: ";
  cin >> list[1];

  for (int i = 2; i <= numint - 1; i++) {

    if (list[0] > list[1]) {
      int swap = list[1];
      list[1] = list[0];
      list[0] = swap;

    }

    cout << "\nEnter value #" << i + 1 << ": ";
    cin >> integer;

    if (integer > list[0])
      list[0] = integer;

    
  }

  cout << endl << list[0] << " is your second largest number!";
}
