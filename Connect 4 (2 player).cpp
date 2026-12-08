#include <iostream>
#include <string>
#include <cstdlib>
#include <chrono>
#include <thread>
using namespace std;

char column, player;
int pos;
string row[7];
bool columnFull;

// Input 1: amount of time
// Input 2: time unit (s = seconds, ms = milliseconds)
void sleep(int t, string u) {
  using namespace this_thread;
  using namespace chrono;

  sleep_for(nanoseconds(10));
  if (u == "s") 
    sleep_until(system_clock::now() + seconds(t));
  else if (u == "ms")
    sleep_until(system_clock::now() + milliseconds(t));
  else {
    cout << "ERROR: Failed to identify unit used in function 'sleep'";
    exit(0);
    
  }
}

char board() {
  system("clear");
  cout << "  A B C D E F G    \n";
  cout << "_               _  " << endl;
  for (int i = 7; i > 0; i--) cout << row[i] << endl;
  cout << "^^^^^^^^^^^^^^^^^  \n\n" << endl;
  
  /* Debug
  cout << "Row 1 is: " << row[1] << endl;
  cout << "Row 1, Column 3 is: " << row[1][2] << endl;
  */
  
  return 0;
}

int position(char col) {
  if (col >= 'a' && col <= 'g')
    return (col - 'a') * 2 + 2;
  else
    return 0;
}

bool piece(char pl, int pos) {
  
  /*
  bool k;
  for (int i = 1; i <= 7; i++) {
    if (row[i][pos] == ' ') {
      row[i][pos] = pl;
      k = false;
      break;
    }
    else
      k = true;
  }  
  return k;
  */
  bool k;
  for (int i = 7; i >= 1; i--) {
    if (row[i][pos] == ' ') {
      row[i][pos] = pl;
      k = false;

      if (row[i-1][pos] == ' ') {
        board();
        sleep(175, "ms");
        row[i][pos] = ' ';
        continue;
        
      }
      break;
    }
    else
      k = true;
  }
  return k;
}

bool win(char pl) {
  for (int i = 1; i <= 7; i++) {
    for (int j = 2; j <= 14; j+=2) {
      // cout << "Row: " << i << ", Column: " << j << " is '" << row[i][j] << "'\n";

      // Left --> Right (Horizontal)
      if (row[i][j] == pl && row[i][j] == row[i][j+2] && row[i][j] == row[i][j+4] && row[i][j] == row[i][j+6]) {
        /* Debug
        cout << "Left --> Right";
        cout << "Row: " << i << ", Column: " << j << " is '" << row[i][j] << "'\n";
        */
        return true;
      }

      // Bottom --> Top (Vertical)
      if (row[i][j] == pl && row[i][j] == row[i+1][j] && row[i][j] == row[i+2][j] && row[i][j] == row[i+3][j]) {
        /* Debug
        cout << "Bottom --> Top";
        cout << "Row: " << i << ", Column: " << j << " is '" << row[i][j] << "'\n";
        */
        return true;
      }

      // Bottom Left --> Top Right (Diagonal)
      if (row[i][j] == pl && row[i][j] == row[i+1][j+2] && row[i][j] == row[i+2][j+4] && row[i][j] == row[i+3][j+6]) {
        /* Debug
        cout << "BLeft --> TRight";
        cout << "Row: " << i << ", Column: " << j << " is '" << row[i][j] << "'\n";
        */
        return true;
      }

      // Top Left --> Bottom Right (Diagonal)
      if (row[i][j] == pl && row[i][j] == row[i-1][j+2] && row[i][j] == row[i-2][j+4] && row[i][j] == row[i-3][j+6]) {
        /* Debug
        cout << "TLeft --> BRight";
        cout << "Row: " << i << ", Column: " << j << " is '" << row[i][j] << "'\n";
        */
        return true;

      }
    }
  }
  return false;
}

void playerWin(char player) {
  int playerN;
  
  if (player == 'X')
    playerN = 1;
  else if (player == 'O')
    playerN = 2;
  else {
    cout << "ERROR: Failed to identify player number in function 'playerWin'";
    exit(0);
  }
  
  cout << "\nPlayer " << playerN << " has Connected 4! Congratulations!" << endl;
  exit(0);
  
}



int main() {
  system("clear");
  
  for (int i = 1; i <= 17; i++) {
    row[i] = "|               |";
  }
  
  cout << "\nWelcome to Connect 4! To win, you must connect four of your pieces together horizontally, vertically, or diagonally." << endl;
  sleep(3, "s");

  // Main gameplay loop
  while(true) {

    // Display the board and check for a win
    board();
    sleep(250, "ms");
    if (win('O'))
      playerWin('O');

    
    
    // Player 1
    while(true) {
      
      // Column choice
      cout << "(P1 | X) What column? (a-g): ";
      cin >> column;
      column = tolower(column);
  
      // Set the position (pos) and check if the inputted column is valid
      pos = position(column);
      if (pos == 0) {
        cout << "Sorry, that column is not valid. Enter a letter (a-g).\n\n";
        sleep(1, "s");
        continue; 
      } 
      // Place piece in the lowest available position (X)
      bool columnFull = piece('X', pos);
      if (columnFull) {
        cout << "Sorry, that column is full.\n\n";
        sleep(1, "s");
        continue;
      }
      break;
    }

    // Display the board and check for a win
    board();
    sleep(500, "ms");
    if (win('X'))
      playerWin('X');
  
    // Player 2
    while(true) {
      
      // Column choice
      cout << "(P2 | O) What column? (a-g): ";
      cin >> column;
      column = tolower(column);
  
      // Set the position (pos) and check if the inputted column is valid
      pos = position(column);
      if (pos == 0) {
        cout << "Sorry, that column is not valid. Enter a letter (a-g).\n\n";
        sleep(1, "s");
        continue; 
      } 
      
      // Place piece in the lowest available position (O)
      bool columnFull = piece('O', pos);
      if (columnFull) {
        cout << "Sorry, that column is full.\n\n";
        sleep(1, "s");
        continue;
      }
      break;
    }
  }
  return 0;
}
  

  
