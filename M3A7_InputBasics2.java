//Prog: Input Basics 2
//Name: Cyberlit
//Date: Sept 25, 2024
//Desc: Your favourite color and hobby put into a sentence.

package RiffelCompSci;
import java.util.Scanner; //imports the scanner
public class M3A7_InputBasics2

{
  public static void main (String[] args) //Main method:
  {
      Scanner keyboard = new Scanner(System.in); //Connects the newly created scanner to keyboard
      
      System.out.print("\nWhat is your favourite color?: "); //User input for their favourite color
      String Favcolor = keyboard.next(); //Method that instructs the Scanner to return the next string that is entered.    
      System.out.print("What is your favourite hobby?: "); //Line 15 ditto but with their hobby
      String Favhobby = keyboard.next();
      
      System.out.println("\nYour favourite color is "+(Favcolor)+", and your favourite hobby is "+(Favhobby)+". Wowzers!");
      //Variables favcolor and favhobby are connected into a sentence to display their data.
  }
}