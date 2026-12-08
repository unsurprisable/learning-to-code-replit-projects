using System;

class Program {

  public static string[] names;
  
  public static void Main (string[] args) {

    Console.WriteLine("Hello very real teacher. What are your students' first names? (separated by spaces)");
    
    names = Console.ReadLine().Split(' ');

    Console.WriteLine("-----------------------------");

    // OrganizeNames();
    Array.Sort(names);
    for (int i = 0; i < names.Length; i++)
    {
      Console.WriteLine(names[i]);
    }
  }

  static void OrganizeNames()
  {
    string tempName;
    for (int j = 0; j < names.Length; j++)
    {
      for(int i = 0; i < names.Length - 1; i++) 
      {
        if (names[i][0] > names[i+1][0])
        {
        Console.WriteLine("Organizing list");
        tempName = names[i];
        names[i] = names[i+1];
        names[i+1] = tempName;
        }
      }
    }
  }
}
