//Prog: Cool Numebrs - Runner
//Name: Cyberlit
//Date: Oct 24, 2024
//Desc: Finding what number from a range of 6 - user inputed number is a cool number.

package RiffelCompSci;
public class M4A19_CoolNumbers_Methods 


{
	//Instance variables
    private int Number; 
    public int Count; //Made public to be used anywhere in the program, has a base value of 0.
    
	public void Set(int UserNum) //Constructor that initializes the instance variable (User input int is passed to here)
	{
		Number = UserNum;
	}
		
	public boolean CheckCoolNum(int NumberHere) //Boolean method that checks if a number is a cool number
	{
		return (NumberHere%3 == 1) & (NumberHere%4 == 1) & (NumberHere%5 == 1) & (NumberHere%6 == 1); //Booleans that are returned
	}
	
	
	public void Loop() //Method with the loop
	{
		System.out.print("\nHere are the cool numbers in that range: "); 
		for (int NumRange = 6; NumRange < Number ; NumRange++) //For loop that starts at 6, ends at the user inputed number, and is constantly increasing by 1 until the user inputed number.
		{
			if (CheckCoolNum(NumRange)) //Conditional checking if a number in the range is a cool number using the method above
			{
				Count += 1; //Adds 1 to the count for each cool number in the range
				if (Count > 0) //Count is greater tham 0
				{
					System.out.print(NumRange + ", "); //Prints out each cool number from the range
				}
				else //If the count is not greater than 0, which could only mean if the count is equal to 0. Does not print out any number.
				{
				}
			}
		}
	}
			
	public void PrintCount() //Method that prints the count of cool numbers.
	{
		System.out.println("\n" + (Count) + " Cool numbers between 6 - " + (Number));
	}
}