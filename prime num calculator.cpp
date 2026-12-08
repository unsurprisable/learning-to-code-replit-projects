#include <iostream>
using namespace std;

int main() {

  int num;
  bool prime = true;
  
  cout << "\nWhat number do you want to test as prime?: ";
  cin >> num;

  for(int i = 2; i < num; i++) {

    if (num%i == 0) {
      cout << "\nIt is not prime!";
      prime = false;
      break;
    }
  
    }

  if (prime == true) {
    cout << "\nIts prime ;(";
  }


}
