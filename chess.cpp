// Still try to figure out how to display color; More board types;

#include <iostream>
#include <string>
#include <cstdlib>
#include <chrono>
#include <thread>
using namespace std;

string color[8];
string row[8];
string flipped[8];
string flippedcolor[8];
string rookMoved[8];

char tempPiece, tempNewPiece, tempColor, tempNewColor;

bool gameover;
bool whiteKingMoved, blackKingMoved, castled;

// Create a timed delay in the code (amount of time; unit)
//         Units: seconds ("s"), milliseconds ("ms") --^ 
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

// Create a prompt to hit any key to continue (pauses the code)
void pause() {
  string choice;
  cout << "\nHit any key to continue...  " << endl;
  cin >> choice;
}

// Display the current board state (clear the screen 1 or not 0)
void board(bool clear) {
  if (clear)
    system("clear");
  
  cout <<       "  ┌───┬───┬───┬───┬───┬───┬───┬───┐" << endl;
  for (int i = 8; i >= 1; i--) {
    cout << i;
    cout << row[i];
    if (i > 1)
      cout << "\n  ├───┼───┼───┼───┼───┼───┼───┼───┤" << endl;
    else
      cout << "\n  └───┴───┴───┴───┴───┴───┴───┴───┘" << endl;
  }
  cout <<       "    a   b   c   d   e   f   g   h \n" << endl;
}

// Converts characters a-h - columns - to their numerical counterpart for use in board editing
int n(char col) {
  int newcol = (col % 8);
  if (newcol < 8) {
    if (newcol == 0)
      newcol = 8;
    return (newcol * 6) - 1;
  }
  else {
    cout << "\n\nERROR: Incorrect column entered for function 'c'";
  exit(0);
  } 
}

// Changes a number to positive or negative based on player color - to be used inside the 'illegalMove' function.
int f(int value, char pC) {
  if (pC == 'W')
    return value;
  else
    return (value*=-1);
}

// View flipped board (for black's turn)
void flippedBoard(bool clear) {
  if (clear)
    system("clear");

  // Mirror the board diagonally
  for (int i = 1, j = 8; i <= 8 && j >= 1; i++, j--) {
    for (int b = n('a'), k = n('h'); b <= n('h') && k >= n('a'); b+=6, k -=6) {
    flipped[i][b] = row[j][k];
    }
  }
  
  cout <<       "  ┌───┬───┬───┬───┬───┬───┬───┬───┐" << endl;
  for (int i = 1; i <= 8; i++) {
    cout << i;
    cout << flipped[9 - i];
    
    if (i < 8)
      cout << "\n  ├───┼───┼───┼───┼───┼───┼───┼───┤" << endl;
    else
      cout << "\n  └───┴───┴───┴───┴───┴───┴───┴───┘" << endl;
  }
  cout <<       "    h   g   f   e   d   c   b   a \n" << endl;
}

// Dispaly the color board (clear the screen 1 or not 0)
void colorBoard(bool clear) {
  if (clear)
    system("clear");
  
  cout <<       "  ┌───┬───┬───┬───┬───┬───┬───┬───┐" << endl;
  for (int i = 8; i >= 1; i--) {
    cout << i;
    cout << color[i];
    if (i > 1)
      cout << "\n  ├───┼───┼───┼───┼───┼───┼───┼───┤" << endl;
    else
      cout << "\n  └───┴───┴───┴───┴───┴───┴───┴───┘" << endl;
  }
  cout <<       "    a   b   c   d   e   f   g   h \n" << endl;
}

// View flipped color board (for black's turn)
void flippedColor(bool clear) {
  if (clear)
    system("clear");

  // Mirror the board diagonally
  for (int i = 1, j = 8; i <= 8 && j >= 1; i++, j--) {
    for (int b = n('a'), k = n('h'); b <= n('h') && k >= n('a'); b+=6, k -=6) {
    flippedcolor[i][b] = color[j][k];
    }
  }
  
  cout <<       "  ┌───┬───┬───┬───┬───┬───┬───┬───┐" << endl;
  for (int i = 1; i <= 8; i++) {
    cout << i;
    cout << flippedcolor[9 - i];
    
    if (i < 8)
      cout << "\n  ├───┼───┼───┼───┼───┼───┼───┼───┤" << endl;
    else
      cout << "\n  └───┴───┴───┴───┴───┴───┴───┴───┘" << endl;
  }
  cout <<       "    h   g   f   e   d   c   b   a \n" << endl;
}

// Prompts the player if they want to see the color board or not (white 'W' or black 'B')
void viewColorBoard(char playerColor) {
  string choice;
  
  cout << "(" << playerColor << ") View color-coded board? (y/n): ";
  cin >> choice;

  if (choice == "y") {
    cout << endl;
    if (playerColor == 'W') colorBoard(0);
    else flippedColor(0);
    sleep(1, "s");
  }
  else {
    sleep(100, "ms");
    if (playerColor == 'W') board(1);
    else flippedBoard(1);
  }
}

// Check if a move is legal - to be used inside the 'move' function.
bool illegalMove(char col, int rows, char newCol, int newRows, char pC) {
  char position = row[rows][col];
  char newPosition = row[newRows][newCol];

  // OFF BOARD
  if (col > n('h') || col < n('a') || newCol > n('h') || newCol < n('a') || rows > 8 || rows < 1 || newRows > 8 || newRows < 1)
    return 1;

  // SELF-HARM (also check for no movement like 'e1e1')
  if (color[rows][col] == color[newRows][newCol])
    return 1;

  // NON-PIECE SELECTED
  if (row[rows][col] == ' ') {
    cout << "\nSorry, please choose a piece." << endl;
    return 1;
  }

  // INCORRECT PLAYER COLOR
    if (color[rows][col] != pC) {
      cout << "\nSorry, please choose a piece of your own player color. Refer to the color-coded board if you are not sure which pieces are what color." << endl;
      return 1;
    }

  // PAWNS
  if (position == 'i') {
    if (((row[newRows][newCol] == ' ' && newRows == rows+f(1, pC) && newCol == col) || // e2 --> e3 (up 1)
      (row[rows+f(1, pC)][col] == ' ' && row[rows+f(2, pC)][col] == ' ' && col == newCol && rows+f(2, pC) == newRows && (rows == 2 || rows == 7)) || // e2 --> e4 (up 2)
      (row[rows+f(1, pC)][col+6] != ' ' && newRows-f(1, pC) == rows && newCol-6 == col) || // e2 x--> f3 (up 1, right 1)
      (row[rows+f(1, pC)][col-6] != ' ' && newRows-f(1, pC) == rows && newCol+6 == col))) // e2 x--> d3 (up 1, left 1)
      return 0;
    else
      return 1;
  }


  
  // KNIGHTS
  if (position == 'n') {
    int knightA = 2, knightB = 6;

    // Check the eight squares that a knight can normally move to
    for (int i = 0; i < 8; i++) {
      if (newRows == rows+knightA && newCol == col+knightB)
        break;
      
      if(i==0) knightB-=12;
      if(i==1) {knightA--; knightB-=6;}
      if(i==2) knightA-=2;
      if(i==3) {knightA--; knightB+=6;}
      if(i==4) knightB+=12;
      if(i==5) {knightA++; knightB+=6;}
      if(i==6) knightA+=2;
      if(i==7) return 1;
    }
  }



  // ROOKS
  if (position == 'r') {
    int vertical, horizontal;

    // Checks for illegal diagonal moves
    if (newCol != col && newRows != rows)
      return 1;
    
    // Determine if the rook movement is vertical; assign loop values accordingly
    if (newCol == col) {
      if (newRows < rows) vertical = -1;
      if (newRows > rows) vertical = 1;
      
      // Check if pieces are in the way of its path
      for (int i = rows + vertical; i != newRows; i += vertical) {
        if (row[i][col] != ' ')
          return 1;
      }
    }

    // Determine if the rook movement is horizontal; assign loop values accordingly
    if (newRows == rows) {
      if (newCol < col) horizontal = -6;
      if (newCol > col) horizontal = 6;

      // Check if pieces are in the way of its path
      for (int i = col + horizontal; i != newCol; i += horizontal) {
        if (row[rows][i] != ' ')
          return 1;
      }
    }
  }



  // BISHOPS
  if (position == 'b') {
    int vertical, horizontal;
    
    // Check for illegal vertical/horizontal moves
    if (newRows == rows || newCol == col)
      return 1;

    // Check for non-diagonal move (not a form of 'y = x')
    if (abs(newRows - rows) != (abs(newCol - col) / 6))
      return 1;

    // Assigning loop values based on direction of movement
    if (newRows < rows) vertical = -1; 
    else if (newRows > rows) vertical = 1; 

    if (newCol < col) horizontal = -6; 
    else if (newCol > col) horizontal = 6;

    // Check if pieces are in the way of its path
    for(int rw = rows + vertical, cl = col + horizontal; rw != newRows; rw += vertical, cl += horizontal) {
      
      if (row[rw][cl] != ' ' && rw != newRows && cl != newCol) 
        return 1;

      if ((rw > 8 || rw < 1) || (cl > n('h') || cl < n('a')))
        return 1; 
    }
  }



  // KING 
  if (position == 'K') {

    // Castling
        // If (the player's king hasn't moved)
        // Staying on the same row
        // If (the player is moving the king two spaces to the left or three to the right)
          // If (there is a rook of same color three spaces to the left or four to the right)
        // If there are any pieces in the way
        // (after temp move) if the king becomes checked, move king AND rook back
    if (
      ((pC == 'W' && !whiteKingMoved) || (pC == 'B' && !blackKingMoved)) &&
      (rows == newRows) &&
      (col+12 == newCol && row[rows][col+18] == 'r' && color[rows][col+18] == pC &&
        row[rows][col+6] == ' ' && row[rows][col+12] == ' ') ||
      (col-12 == newCol && row[rows][col-24] == 'r' && color[rows][col-24] == pC &&
        row[rows][col-6] == ' ' && row[rows][col-12] == ' ' && row[rows][col-18] == ' ')
      ) {
      
      // Movement
      row[rows][col] = ' ';
      color[rows][col] = ' ';
      row[newRows][newCol] = 'K';
      color[newRows][newCol] = pC;
      
      if (col+12 == newCol) {
        row[rows][col+18] = ' ';
        color[rows][col+18] = ' ';
        row[rows][col+6] = 'r';
        color[rows][col+6] = pC;
      }
      else if (col-12 == newCol) {
        row[rows][col-24] = ' ';
        color[rows][col-24] = ' ';
        row[rows][col-6] = 'r';
        color[rows][col-6] = pC;
      }
      
      castled = true;
      return 0;
    }

    // Basic Moves
    int kingA = 1, kingB = -6;

    for (int i = 0; i < 8; i++) {
      if (newRows == rows+kingA && newCol == col+kingB)
        break;

      if(i==0) kingB = 0;
      if(i==1) kingB = 6;
      if(i==2) kingA = 0;
      if(i==3) kingA = -1;
      if(i==4) kingB = 0;
      if(i==5) kingB = -6;
      if(i==6) kingA = 0;
      if(i==7) return 1;
    }
    if (pC == 'W') whiteKingMoved = true;
    else blackKingMoved = true;
  }



  // QUEEN
  if (position == 'Q') {
    int vertical, horizontal;

    // if ((1 != 0 && 4 != 3 || newCol != col)
    // Check for non-diagonal or horizontal move (not a form of 'y = x')
    if ((abs(newRows - rows) != (abs(newCol - col) / 6)) && newRows != rows && newCol != col) {
      return 1;
    }

    // Assigning loop values based on direction of movement
    if (newRows < rows) vertical = -1; 
    else if (newRows > rows) vertical = 1;
    else vertical = 0;

    if (newCol < col) horizontal = -6; 
    else if (newCol > col) horizontal = 6;
    else horizontal = 0;

    // Check if pieces are in the way of its path
    for(int rw = rows + vertical, cl = col + horizontal; rw != newRows && cl != newCol; rw += vertical, cl += horizontal) {

  //   if (row[4][18] != ' ' && 4 != 4 && 24 != 42)  {
      if (row[rw][cl] != ' ')  {
        return 1;
      }

      if ((rw > 8 || rw < 1) || (cl > n('h') || cl < n('a'))) {
        return 1; 
      }
    }

    vertical = 0, horizontal = 0;
    
    // Determine if the movement is vertical; assign loop values accordingly
    if (newCol == col) {
      if (newRows < rows) vertical = -1;
      if (newRows > rows) vertical = 1;
      
      // Check if pieces are in the way of its path
      for (int i = rows + vertical; i != newRows; i += vertical) {
        if (row[i][col] != ' ') {
          return 1;
        }
      }
    }

    // Determine if the movement is horizontal; assign loop values accordingly
    if (newRows == rows) {
      if (newCol < col) horizontal = -6;
      if (newCol > col) horizontal = 6;

      // Check if pieces are in the way of its path
      for (int i = col + horizontal; i != newCol; i += horizontal) {
        if (row[rows][i] != ' ') {
          return 1;
        }
      }
    }
  }
  

  return 0;
}

// Check if the player is in check
bool inCheck(char pC) {

  int kR, kC;
  char NpC;
  // Stage of loop (1 = scanning for king; 2 = scanning for any checks on the king; 3 = full loop completed with no checks found)
  int stage = 1;

  // Scan every square on the board
  for (int r = 1; r <= 8; r++) {
    for (int c = n('a'); c <= n('h'); c+=6) {
      //cout << "\nChecking at row " << r << " column " << c << endl;
      
      // Stage 1: Store the value of the player's king and break the loop
      if (row[r][c] == 'K' && color[r][c] == pC && stage == 1) {
        kR = r; kC = c; stage = 2;
        /*cout << "King found at row " << kR << " column " << kC << endl;
        sleep(5, "s");*/
        break;
      }

      // Stage 2: Scan the board for any pieces of the opposite color who have a legal move on the king
      //sleep(100, "ms");
      if (color[r][c] != ' ' && color[r][c] != pC && stage == 3) {
        if (pC == 'W') NpC = 'B'; else NpC = 'W';
        /*cout << "Assigned NpC " << NpC << " with move location: row " << kR << " column " << kC << endl;
        sleep(2, "s");*/
        if (!illegalMove(c, r, kC, kR, NpC)) {
          /*cout << "Found check" << endl;
          sleep(5, "s");*/
          return 1;
        }
        /*else {
          cout << "Failed the legal move check on the king. Output: " << illegalMove(c, r, kC, kR, NpC) << endl;
          cout << "Values: r " << r << ", c " << c << ", kR " << kR << ", kC " << kC << endl;
          sleep(3, "s");
        }*/
        // row 6 column 41
        // row 6 column 35
        // row 7 column 23
      }
    }
    // Reset loop values after king has been found to begin scanning for any checks
    if (stage == 2) {
      r = 0;
      stage = 3;
      continue;
    }
  }

  if (kR == 0 && kC == 0) {
    cout << "\n\nThe king couldn't be found in function 'inCheck'" << endl;
    exit(0);
  }

  /*cout << "Ending function" << endl;
  sleep(5, "s");
  exit(0);*/
  return 0;
}

// Check if the player's move caused checkmate
bool gaveCheckmate(char pC) {
  char NpC;

  if (pC == 'W') NpC = 'B'; else NpC = 'W';

  if (!inCheck(NpC))
    return 0;

// Too much nesting... checks for a piece of the opposite color, then tries to move it to every position
  // Check for a piece
  for (int r = 1; r <= 8; r++) {
    for (int c = n('a'); c <= n('h'); c+=6) {

      // Check for legal moves of that piece
      if (color[r][c] == NpC) {
        for (int Pr = 1; Pr <= 8; Pr++) {
          for (int Pc = n('a'); Pc <= n('h'); Pc+=6) {

            // If a move is legal, check if doing it protects the king. 
            if (!illegalMove(c, r, Pc, Pr, NpC)) {
              
              // Temporarily store old piece location
              tempPiece = row[r][c];
              tempNewPiece = row[Pr][Pc];
              tempColor = color[r][c];
              tempNewColor = color[Pr][Pc];
              
              // Movement
              row[r][c] = ' ';
              color[r][c] = ' ';
              row[Pr][Pc] = tempPiece;
              color[Pr][Pc] = NpC;

              if (inCheck(NpC)) {
                row[r][c] = tempPiece;
                color[r][c] = tempColor;
                row[Pr][Pc] = tempNewPiece;
                color[Pr][Pc] = tempNewColor;
              }
              else {
                row[r][c] = tempPiece;
                color[r][c] = tempColor;
                row[Pr][Pc] = tempNewPiece;
                color[Pr][Pc] = tempNewColor;
                
                return 0;
              }
            }
          }
        }
      }
    }
  }
  return 1;
}

// Move an existing piece to a new location. (column; row; new column; new row; display board; white 'W' or black 'B' turn)
bool move(char col, int rows, char newCol, int newRows, bool display, char playerColor) {
  
  col = n(col);
  newCol = n(newCol);
  
  char piece = row[rows][col];

  // Now check for legal moves
  if (illegalMove(col, rows, newCol, newRows, playerColor)) {
    cout << "\nSorry, that is not a legal move. If you don't know how to play chess, you should probably look that up ;)" << endl;
    return 1;
  }

  if (!castled) {
    // Temporarily store old piece location
    tempPiece = row[rows][col];
    tempNewPiece = row[newRows][newCol];
    tempColor = color[rows][col];
    tempNewColor = color[newRows][newCol];
    
    // Movement
    row[rows][col] = ' ';
    color[rows][col] = ' ';
    row[newRows][newCol] = piece;
    color[newRows][newCol] = playerColor;
  }
  
  if (inCheck(playerColor)) {
    cout << "\nSorry, you are in check. You must defend your king before making another move." << endl;
    if (castled) {
      row[rows][col] = 'K';
      color[rows][col] = playerColor;
      row[newRows][newCol] = ' ';
      color[newRows][newCol] = ' ';
      
      if (col+12 == newCol) {
        row[rows][col+18] = 'r';
        color[rows][col+18] = playerColor;
        row[rows][col+6] = ' ';
        color[rows][col+6] = ' ';
      }
      else if (col-12 == newCol) {
        row[rows][col-24] = 'r';
        color[rows][col-24] = playerColor;
        row[rows][col-6] = ' ';
        color[rows][col-6] = ' ';
      }
    }
    else {
    row[rows][col] = tempPiece;
    row[newRows][newCol] = tempNewPiece;
    color[rows][col] = tempColor;
    color[newRows][newCol] = tempNewColor;
    }
    return 1;
  }

  // Display the board or not
  if (display) {
    sleep(500, "ms");
    if (playerColor == 'W') board(1);
    else flippedBoard(1);
  }
  
  if (gaveCheckmate(playerColor))
    gameover = true;

  castled = false;
  return 0;
}

// Create a piece at the desired point. (column; row; piece type; white 'W' or black 'B')
void create(char col, int rows, char piece, char pieceColor) {
  col = n(col);
  row[rows][col] = piece;

  if (pieceColor == 'W') {
    color[rows][col] = 'W';
  }
  else
    color[rows][col] = 'B';
}

// Runs on startup; applies a piece layout to the board and runs necessary functions. (layout type)
bool initialize(string type) {
  // Startup functions -------------

  // Create static board elements
  for (int i = 1; i <= 8; i++) {
    row[i]     = " │   │   │   │   │   │   │   │   │";
    color[i]   = " │   │   │   │   │   │   │   │   │";
    flipped[i] = " │   │   │   │   │   │   │   │   │";
    flippedcolor[i]  = " │   │   │   │   │   │   │   │   │";
  }
  
  if (type == "default") {
    // White
    create('a', 1, 'r', 'W');
    create('b', 1, 'n', 'W');
    create('c', 1, 'b', 'W');
    create('d', 1, 'Q', 'W');
    create('e', 1, 'K', 'W');
    create('f', 1, 'b', 'W');
    create('g', 1, 'n', 'W');
    create('h', 1, 'r', 'W');
    
    create('a', 2, 'i', 'W');
    create('b', 2, 'i', 'W');
    create('c', 2, 'i', 'W');
    create('d', 2, 'i', 'W');
    create('e', 2, 'i', 'W');
    create('f', 2, 'i', 'W');
    create('g', 2, 'i', 'W');
    create('h', 2, 'i', 'W');

    // Black
    create('a', 8, 'r', 'B');
    create('b', 8, 'n', 'B');
    create('c', 8, 'b', 'B');
    create('d', 8, 'Q', 'B');
    create('e', 8, 'K', 'B');
    create('f', 8, 'b', 'B');
    create('g', 8, 'n', 'B');
    create('h', 8, 'r', 'B');
    
    create('a', 7, 'i', 'B');
    create('b', 7, 'i', 'B');
    create('c', 7, 'i', 'B');
    create('d', 7, 'i', 'B');
    create('e', 7, 'i', 'B');
    create('f', 7, 'i', 'B');
    create('g', 7, 'i', 'B');
    create('h', 7, 'i', 'B');
  }

  if (type == "sandbox") {
    // White
    create('e', 3, 'r', 'W');
    create('c', 3, 'n', 'W');
    create('e', 2, 'b', 'W');
    create('d', 2, 'i', 'W');
    create('b', 3, 'Q', 'W');
    create('g', 4, 'K', 'W');

    // Black
    create('d', 6, 'r', 'B');
    create('f', 6, 'n', 'B');
    create('d', 7, 'b', 'B');
    create('e', 7, 'i', 'B');
    create('g', 6, 'Q', 'B');
    create('b', 5, 'K', 'B');
  }
  return 0;
}



int main()  {

  char col, newCol;
  int rows, newRows;
  string choice, format;
  
  system("clear");
  while(true) {
    cout << "How to play: to make a move, enter the column letter and row of the piece you want to move.\nThen, enter the column letter and row that you want the piece to move to.\nDO NOT USE SPACES!\n(Example: to move e2 to e4, enter 'e2e4')\n\nPlease select your game format to continue. The selections are:\n\n'default'\n'sandbox'\n\nPlease choose here: ";
    cin >> format;
    if (format != "default" && format != "sandbox") {
      cout << "\n\n\nSorry, that is an invalid format." << endl;
      sleep(2, "s");
      continue;
    }
    break;
  }
  
  system("clear");

  initialize(format);

  // Gameplay Loop
  while (true) {
    if (gameover) {
      cout << "\nCongratulations to Black! You have won by checkmate." << endl;
      exit(0);
    }
    board(1);
    
    // White - Color Board
    viewColorBoard('W');

    // White - Move
    while (true) {
      
      cout << "(W) White to move: ";
      cin >> choice;

      
      if (choice == "skip")
        break;
      

      // Check if the move is correctly formatted
      if (choice.length() != 4 || (choice[0] < 97 && choice[0] > 104) || (choice[1] < 49 && choice[1] > 56) || (choice[2] < 97 && choice[2] > 104) || (choice[3] < 49 && choice[3] > 56)) {
        cout << "Please input the move like this: 'e2e4' instead of this: '" << choice << "'" << endl;
        sleep(2, "s");
        board(1);
        continue;
      }

      col = choice[0];
      newCol = choice[2];

      rows = ((int(choice[1]) - 3) % 9);
      newRows = ((int(choice[3]) - 3) % 9);
      
      if (move(col, rows, newCol, newRows, 1, 'W')) {
        sleep(3, "s");
        board(1);
        viewColorBoard('W');
        continue;
      }
      else
        break;
    }

    if (gameover) {
      cout << "\nCongratulations to White! You have won by checkmate." << endl;
      exit(0);
    }

    flippedBoard(1);
    
    // Black - Color Board
    viewColorBoard('B');
    
    // Black - Move
    while (true) {
      cout << "(B) Black to move: ";
      cin >> choice;

      
      if (choice == "skip")
        break;

      
      // Check if the move is correctly formatted
      if (choice.length() != 4 || (choice[0] < 97 && choice[0] > 104) || (choice[1] < 49 && choice[1] > 56) || (choice[2] < 97 && choice[2] > 104) || (choice[3] < 49 && choice[3] > 56)) {
        cout << "Please input the move like this: 'e2e4' instead of this: '" << choice << "'" << endl;
        sleep(2, "s");
        flippedBoard(1);
        continue;
      }

      col = choice[0];
      newCol = choice[2];

      rows = ((int(choice[1]) - 3) % 9);
      newRows = ((int(choice[3]) - 3) % 9);
      
      if (move(col, rows, newCol, newRows, 1, 'B')) {
        sleep(3, "s");
        flippedBoard(1);
        viewColorBoard('B');
        continue;
      }
      else
        break;
    }
  }
  return 0;
}
