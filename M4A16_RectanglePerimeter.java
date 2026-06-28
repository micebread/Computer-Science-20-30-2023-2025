//Prog: Rectangle Perimeter Methods
//Name: Cyberlit
//Date: Oct 19, 2024
//Desc: Perimeter of two user inputed integers


package RiffelCompSci;
public class M4A16_RectanglePerimeter 

{
	//Instance variables
    private int L1;
    private int W1;
    public int Perimeter; //Made public to be used in the methods in this program
    
	public void Set(int PeriLength, int PeriWidth) //Constructor that initializes the instance variables
	{
		L1 = PeriLength;
		W1 = PeriWidth;
	}
		
	public int Calculate() //Int method that returns the operation for the perimeter of the user inputed length and width
	{
		return Perimeter = (2*L1 + 2*W1); //Returns the variable Perimeter so that it can be used in other methods
	}
			
	public void Print() //Print method that connects the user inputs and calculation
	{
		System.out.println("The perimeter of length = " + (L1) + " and width = " + (W1) + " is " + (Perimeter) + ".\n");
	}
}