//Prog: Greater or Less Than
//Name: Cyberlit
//Date: Oct 3, 2024
//Desc: Conditionals for two user inputed integers

package RiffelCompSci;
import java.util.Scanner; //imports the scanner
public class M4A13_BigSmall_OLD
{
	public static void main ( String[] args ) //Main method
	{
		Scanner keyboard = new Scanner(System.in); //Connects the newly created scanner to keyboard
		
		//User inputs:
		System.out.print("Enter an integer: ");
		int x = keyboard.nextInt(); //Method that instructs the Scanner to return the next int value that is entered.    
		
		System.out.print("Enter an integer: ");
		int y = keyboard.nextInt();
		
		
		System.out.println("You entered " + (x) + " and " + (y) + "."); //Stating what the user inputed
		System.out.println("\nIs the first integer greater than the second?");
		
		
		//Ifs and else conditionals:
		if (x > y) //Checks if x is greater than y
			System.out.println("Yes.");
		
		else if (x < y) //Ditto but if x is less than y
			
			System.out.println("No.");
		
		else //Ditto but if it's neither greater or less than, which could only mean if they are equal to eachother.
			System.out.println("They are equal.");
	}
}
