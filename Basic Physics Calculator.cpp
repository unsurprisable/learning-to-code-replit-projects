#include <iostream>
#include <chrono>
#include <thread>
#include <cstdlib>
using namespace std;

string path[10] = {"Physics Calculator"};
float weight, mass, height, newheight, gravity = 9.8, GPE, force, dist, work;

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

// Display the directories of the program
void tree(int depth) {
  
  if (depth == 1) 
    cout << "──→ " << path[0] << endl;
    
  else if (depth == 2) {
    cout << "──→ " << path[0] << endl;
    sleep(50, "ms");
    cout << "  ──→ " << path[1] << endl;
  }
    
  else if (depth == 3) {
    cout << "──→ " << path[0] << endl;
    sleep(50, "ms");
    cout << "  ──→ " << path[1] << endl;
    sleep(50, "ms");
    cout << "    ──→ " << path[2] << endl;
  }
    
  else {
    cout << "\n\nError: couldn't create the tree in function 'tree'";
    sleep(2, "s");
    exit(0);
  }

  cout << endl;
}

// Clear the screen and play tree animation
void initree(int depth) {
  system("clear");
  sleep(300, "ms");
  tree(depth);
  sleep(100, "ms");
}


int main() {
  
  bool assign;
  int depth = 1, intchoice;
  string strchoice;

  // Menu
  while(true) {
    while(true) {
    
      system("clear");
      tree(depth);
      
      cout << "┌──────────────────────────────────────────┐" << endl;
      cout << "│ 1. Weight   (mass * gravity)             │" << endl;
      cout << "│ 2. Mass     (weight / gravity)           │" << endl;
      cout << "│ 3. Height   (GPE / weight)               │" << endl;
      cout << "│ 4. GPE      (weight * height)            │" << endl;
      cout << "│ 5. Force    (weight)                     │" << endl;
      cout << "│ 6. Distance (|new height - old height|)  │" << endl;
      cout << "│ 7. Work     (force * distance)           │" << endl;
      cout << "│ ...                                      │" << endl;
      cout << "│ 99. New                                  │" << endl;
      cout << "└──────────────────────────────────────────┘" << endl;
      cout << "\nPlease choose an option (1-99): ";
      cin >> intchoice;
  
      // Check for valid choice
      if ((intchoice >= 1 && intchoice <= 7) || intchoice == 99) {
  
        // Assign variables for the tree
        depth++;
        if      (intchoice == 1) path[1] = "Weight";
        else if (intchoice == 2) path[1] = "Mass";
        else if (intchoice == 3) path[1] = "Height";
        else if (intchoice == 4) path[1] = "Gravitational Potential Energy";
        else if (intchoice == 5) path[1] = "Force";
        else if (intchoice == 6) path[1] = "Distance";
        else if (intchoice == 7) path[1] = "Work";
  
        break;
      }
      else {
        cout << "\n\nSorry, that is not a valid option." << endl;
        sleep(1, "s");
        continue;
      }
    }

  // Initializing the new page
    initree(depth);

    // Weight
    if (intchoice == 1) {
  
      // Choose between assigning variable or finding value
      while (true) {
        cout << "Assign value (y) or find value (n): ";
        cin >> strchoice;
        
        if (strchoice == "y" || strchoice == "n") {
          depth++;
          if (strchoice == "y") assign = true;
          else assign = false;
          break;
        }
        else {
          cout << "\n\nPlease enter 'y' or 'n'" << endl;
          sleep(1, "s");
          initree(depth);
        }
      }
  
      if (assign) {
        path[2] = "Assign Value";
        initree(depth);
        
        cout << "Please enter the value: ";
        cin >> weight;
        sleep(250, "ms");
        depth = 1;
        continue;
      }
      else {
        path[2] = "Find Value";
        initree(depth);
        
        if (mass == 0) {
          cout << "Please assign the necessary values before calculating." << endl;
          sleep(2, "s");
          depth = 1;
          continue;
        }

        weight = mass * gravity;
        
        cout << "The weight is: " << weight << " N" << endl;
        sleep(3, "s");
        depth = 1;
        continue;
      }
    }

    // Mass
    if (intchoice == 2) {
  
      // Choose between assigning variable or finding value
      while (true) {
        cout << "Assign value (y) or find value (n): ";
        cin >> strchoice;
        
        if (strchoice == "y" || strchoice == "n") {
          depth++;
          if (strchoice == "y") assign = true;
          else assign = false;
          break;
        }
        else {
          cout << "\n\nPlease enter 'y' or 'n'" << endl;
          sleep(1, "s");
          initree(depth);
        }
      }
  
      if (assign) {
        path[2] = "Assign Value";
        initree(depth);
        
        cout << "Please enter the value: ";
        cin >> mass;
        sleep(250, "ms");
        depth = 1;
        continue;
      }
      else {
        path[2] = "Find Value";
        initree(depth);
        
        if (weight == 0) {
          cout << "Please assign the necessary values before calculating." << endl;
          sleep(2, "s");
          depth = 1;
          continue;
        }

        mass = weight / gravity;
        
        cout << "The mass is: " << mass << " kg" << endl;
        sleep(3, "s");
        depth = 1;
        continue;
      }
    }

    // Height
    if (intchoice == 3) {
  
      // Choose between assigning variable or finding value
      while (true) {
        cout << "Assign value (y) or find value (n): ";
        cin >> strchoice;
        
        if (strchoice == "y" || strchoice == "n") {
          depth++;
          if (strchoice == "y") assign = true;
          else assign = false;
          break;
        }
        else {
          cout << "\n\nPlease enter 'y' or 'n'" << endl;
          sleep(1, "s");
          initree(depth);
        }
      }
  
      if (assign) {
        path[2] = "Assign Value";
        initree(depth);
        
        cout << "Please enter the value: ";
        cin >> height;
        sleep(250, "ms");
        depth = 1;
        continue;
      }
      else {
        path[2] = "Find Value";
        initree(depth);
        
        if (weight == 0 || GPE == 0) {
          cout << "Please assign the necessary values before calculating." << endl;
          sleep(2, "s");
          depth = 1;
          continue;
        }

        height = GPE / weight;
        
        cout << "The height is: " << height << " m" << endl;
        sleep(3, "s");
        depth = 1;
        continue;
      }
    }

    // Gravitational Potential Energy
    if (intchoice == 4) {
  
      // Choose between assigning variable or finding value
      while (true) {
        cout << "Assign value (y) or find value (n): ";
        cin >> strchoice;
        
        if (strchoice == "y" || strchoice == "n") {
          depth++;
          if (strchoice == "y") assign = true;
          else assign = false;
          break;
        }
        else {
          cout << "\n\nPlease enter 'y' or 'n'" << endl;
          sleep(1, "s");
          initree(depth);
        }
      }
  
      if (assign) {
        path[2] = "Assign Value";
        initree(depth);
        
        cout << "Please enter the value: ";
        cin >> GPE;
        sleep(250, "ms");
        depth = 1;
        continue;
      }
      else {
        path[2] = "Find Value";
        initree(depth);
        
        if (weight == 0) {
          cout << "Please assign the necessary values before calculating." << endl;
          sleep(2, "s");
          depth = 1;
          continue;
        }

        GPE = weight * height;
        
        cout << "The GPE is: " << GPE << " J" << endl;
        sleep(3, "s");
        depth = 1;
        continue;
      }
    }

    // Force
    if (intchoice == 5) {
  
      // Choose between assigning variable or finding value
      while (true) {
        cout << "Assign value (y) or find value (n): ";
        cin >> strchoice;
        
        if (strchoice == "y" || strchoice == "n") {
          depth++;
          if (strchoice == "y") assign = true;
          else assign = false;
          break;
        }
        else {
          cout << "\n\nPlease enter 'y' or 'n'" << endl;
          sleep(1, "s");
          initree(depth);
        }
      }
  
      if (assign) {
        path[2] = "Assign Value";
        initree(depth);
        
        cout << "Please enter the value: ";
        cin >> force;
        sleep(250, "ms");
        depth = 1;
        continue;
      }
      else {
        path[2] = "Find Value";
        initree(depth);
        
        if (weight == 0 && mass == 0) {
          cout << "Please assign the necessary values before calculating." << endl;
          sleep(2, "s");
          depth = 1;
          continue;
        }

        if (weight != 0)
          force = weight;
        else
          force = mass * gravity;
        
        cout << "The force is: " << force << " N" << endl;
        sleep(3, "s");
        depth = 1;
        continue;
      }
    }

    // Distance
    if (intchoice == 6) {
  
      // Choose between assigning variable or finding value
      while (true) {
        cout << "Assign value (y) or find value (n): ";
        cin >> strchoice;
        
        if (strchoice == "y" || strchoice == "n") {
          depth++;
          if (strchoice == "y") assign = true;
          else assign = false;
          break;
        }
        else {
          cout << "\n\nPlease enter 'y' or 'n'" << endl;
          sleep(1, "s");
          initree(depth);
        }
      }
  
      if (assign) {
        path[2] = "Assign Value";
        initree(depth);
        
        cout << "Please enter the value: ";
        cin >> dist;
        sleep(250, "ms");
        depth = 1;
        continue;
      }
      else {
        path[2] = "Find Value";
        initree(depth);

        cout << "Please enter the new height: ";
        cin >> newheight;
        sleep(150, "ms");
        cout << endl;
        
        dist = abs(newheight - height);
        
        cout << "The distance is: " << dist << " m" << endl;
        sleep(3, "s");
        depth = 1;
        continue;
      }
    }

    // Work
    if (intchoice == 7) {
  
      // Choose between assigning variable or finding value
      while (true) {
        cout << "Assign value (y) or find value (n): ";
        cin >> strchoice;
        
        if (strchoice == "y" || strchoice == "n") {
          depth++;
          if (strchoice == "y") assign = true;
          else assign = false;
          break;
        }
        else {
          cout << "\n\nPlease enter 'y' or 'n'" << endl;
          sleep(1, "s");
          initree(depth);
        }
      }
  
      if (assign) {
        path[2] = "Assign Value";
        initree(depth);
        
        cout << "Please enter the value: ";
        cin >> work;
        sleep(250, "ms");
        depth = 1;
        continue;
      }
      else {
        path[2] = "Find Value";
        initree(depth);
        
        if (force == 0) {
          cout << "Please assign the necessary values before calculating." << endl;
          sleep(2, "s");
          depth = 1;
          continue;
        }

        work = force * dist;
        
        cout << "The work is: " << work << " J" << endl;
        sleep(3, "s");
        depth = 1;
        continue;
      }
    }

    // New
    if (intchoice == 99) {
      weight=0;
      mass=0;
      height=0;
      newheight=0;
      gravity = 9.8;
      GPE=0;
      force=0;
      dist=0;
      work=0;
      depth=1;
      continue;
    }
  }
}
