//Prog: Factorial Calculator - Methods
//Name: Cyberlit
//Date: Oct 30, 2024
//Desc: Finding the factorial for a user inputed number


package RiffelCompSci;
import java.util.Scanner; //Imports the scanner
public class M4A22_FactCalc_Runner 
{
	public static void main(String[] args) 
	{
		
		int UserNum = 0; //Variable for loop
		Scanner keyboard = new Scanner(System.in); //Creates new Scanner called keyboard
		M4A22_FactCalc_Methods call = new M4A22_FactCalc_Methods(); //Creating new object
		
		
		while (UserNum <= 0) // Forever loop that continues while the user number is below or equal to 0 (any negative number)
		{
			System.out.print("\nEnter a positive number: ");
			UserNum = keyboard.nextInt(); //Returns next int value enter
			
			if (UserNum > 0) //If user number is above 0 (any positive number)
			{
				//Methods from subclass
				call.Set(UserNum);
				call.Loop();
				call.Print();
			}
			
			else //If user number is still below/equal to 0, looping back to the start of the while loop to prompt the user to enter a number again
			{
				System.out.println("Enter a positive number. Try again.");
			}
		}	
	}
}
