using System;

class Program
{
  public class ChessPiece
  {
    public class Transform
    {
      public int[] position = {0, 0};
    }
    
    public char type = 'p';
    public bool isWhite = true;
  }
  
  public static void Main (string[] args) 
  {
    ChessPiece pawn1 = new ChessPiece();
    pawn1.Transform.position[0] = 1; pawn1.type = 'p'; pawn1.isWhite = true;
    
  }

  public void WriteStats(ChessPiece piece)
  {
    Console.WriteLine(piece.position);
    Console.WriteLine(piece.type);
    Console.WriteLine(piece.isWhite);
  }
  
}
