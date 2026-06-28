//Prog: Compound Interest - Methods
//Name: Cyberlit
//Date: Nov 1, 2024
//Desc: Calculating the compound interest of user inputs


package RiffelCompSci;
public class M4A23_CompInt_Methods

{
	private int Principal; private double AnnInt; private int Year; //Instance variables
	
	
	public void Set(int Pri, double Ann, int Yea) //Modifier method - modifies the instance variables
	{
		Principal = Pri;
		AnnInt = Ann;
		Year = Yea;
	}
	public void Loop() //Loop method
	{
		System.out.println("");
		for (int Start = 1; Start < Year+1; Start++) //For loop that starts at 1, and continues until the user inputed year (plus 1), and constantly increases by 1
		{
			double CompInt = Principal*(Math.pow((1 + AnnInt), Start)); //Operation for the compound interest - 1 + the annual interest by the power of the loop numbers (using the math.pow method, all multiplied by the principal amount
			System.out.println("Amount after year " + (Start) + " is $" + Math.round(CompInt*100.0)/100.0); //Prints out each compound interest for each year, compound interest is rounded to 2 decimals (hundreth place) using the math.round method
		}
	}
}
