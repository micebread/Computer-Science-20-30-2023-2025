//Prog: Cool Numebrs - Runner
//Name: Cyberlit
//Date: Oct 24, 2024
//Desc: Finding what number from a range of 6 - user inputed number is a cool number.

package RiffelCompSci;
import java.util.Scanner; //Imports the scanner for user inputs
public class M4A19_CoolNumbers_Runner 
{
	public static void main(String[] args) //Main method
	{
		Scanner keyboard = new Scanner(System.in); //Creates new Scanner called keyboard
		System.out.print("\nEnter a number above 6 to see which numbers between 6 and your number is a cool number.\nEnter: ");
		int Number = keyboard.nextInt(); //Returns next int value enter
		
		M4A19_CoolNumbers_Methods call = new M4A19_CoolNumbers_Methods(); //Creating new object
		
		//Methods from subclass
		call.Set(Number); //Passes the variables from this class to the subclass
		call.Loop();
		call.PrintCount();
	}
}