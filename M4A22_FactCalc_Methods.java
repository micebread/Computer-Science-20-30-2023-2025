//Prog: Factorial Calculator - Methods
//Name: Cyberlit
//Date: Oct 30, 2024
//Desc: Finding the factorial for a user inputed number

package RiffelCompSci;
public class M4A22_FactCalc_Methods 

{
	private int UserNumber; //Instance variable
	public int Factorial = 1; //Variable used throughout the program - represents the Factorial for the user num
	
	
	public void Set(int NumberHere) //Modifier method
	{
		UserNumber = NumberHere;
	}
	
	public void Loop() //Loop method
	{
		System.out.print("Factorial: ");
		for(int PosNum = UserNumber; PosNum > 0; PosNum--) //For loop that starts at the user inputed number, continues until it reaches 0, and constantly decreases by 1.
		{
			System.out.print(PosNum + "*"); //The formula for the factorial
			Factorial *= (PosNum); //Variable (with value of 1) is constantly multiplied by the loops numbers
		}
	}
	
	public void Print() //Print method
	{
		System.out.println("\n\nThe positive factorial of " + (UserNumber) + " is " + (Factorial) + ".");
	}
}
