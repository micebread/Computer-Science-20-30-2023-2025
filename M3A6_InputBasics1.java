//Prog: Input Basics 1
//Name: Cyberlit
//Date: Sept 25, 2024
//Desc: Adding different pairs of data types using the users input.

package RiffelCompSci;
import java.util.Scanner; //imports the scanner
public class M3A6_InputBasics1

{
  public static void main (String[] args) //Main method:
  {
      Scanner keyboard = new Scanner(System.in); //Connects the newly created scanner to keyboard
      
      System.out.print("Enter an integer: "); //Where the user can input a number
      int IntOne = keyboard.nextInt();  //Method that instructs the Scanner to return the next int value that is entered.    
      System.out.print("Enter an integer: ");
      int IntTwo = keyboard.nextInt(); //Ditto but for a second integer
      System.out.println(IntOne+" + "+IntTwo+" = "+(IntOne+IntTwo)+"\n"); //String that shows an operation of the pair of integers being added together.
      //The rest of the code is the exact same but for different data types (doubles, floats, bytes, shorts, and longs)
      
      System.out.print("Enter a double: ");
      double DoubleOne = keyboard.nextInt();  
      System.out.print("Enter another double: ");
      double DoubleTwo = keyboard.nextInt();
      System.out.println(DoubleOne+" + "+DoubleTwo+" = "+(DoubleOne+DoubleTwo)+"\n");
      
      System.out.print("Enter a float: ");
      float FloatOne = keyboard.nextInt();
      System.out.print("Enter another float: ");
      float FloatTwo = keyboard.nextInt();
      System.out.println(FloatOne+" + "+FloatTwo+" = "+(FloatOne+FloatTwo)+"\n");
      
      System.out.print("Enter a short: ");
      short ShortOne = keyboard.nextShort();
      System.out.print("Enter another short: ");
      short ShortTwo = keyboard.nextShort();
      System.out.println(ShortOne+" + "+ShortTwo+" = "+(ShortOne+ShortTwo)+"\n");
      
      System.out.print("Enter an byte: ");
      byte ByteOne = keyboard.nextByte();      
      System.out.print("Enter an byte: ");
      byte ByteTwo = keyboard.nextByte();
      System.out.println(ByteOne+" + "+ByteTwo+" = "+(ByteOne+ByteTwo)+"\n");
      
      System.out.print("Enter an long: ");
      long LongOne = keyboard.nextLong();      
      System.out.print("Enter an long: ");
      long LongTwo = keyboard.nextLong();
      System.out.println(LongOne+" + "+LongTwo+" = "+(LongOne+LongTwo));
   }
}
