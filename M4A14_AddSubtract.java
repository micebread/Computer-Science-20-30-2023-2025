//Prog: Adding and Subtracting
//Name: Cyberlit
//Date: Oct 3, 2024
//Desc: Adding and subtracting user inputed integers.

package RiffelCompSci;
import java.util.Scanner;
public class M4A14_AddSubtract 

{
	public static void main ( String[] args ) //Main method
	{
		Scanner keyboard = new Scanner(System.in); //Connects the newly created scanner to keyboard
		
		//User inputs:
		System.out.print("Enter an integer: ");
		int x = keyboard.nextInt(); //Method that instructs the Scanner to return the next int value that is entered.    
		
		System.out.print("Enter an integer: ");
		int y = keyboard.nextInt();
		
		
		System.out.println("You entered " + (x) + " and " + (y) + ".\n"); //Stating what the user inputed
		
		
		//Ifs and else conditionals:
		if (x > y)
			{
			System.out.println((x) + " is greater.");
			System.out.print((x) + " - " + (y) + " = " + (x-y));
			}
		else if (x < y)
			{
			System.out.println((y) + " is greater.");
			System.out.print((y) + " - " + (x) + " = " + (y-x));
			}
		else 
			{
			System.out.println("They are equal.");
			System.out.print((x) + " + " + (y) + " = " + (x+y));
			}
	}
}

