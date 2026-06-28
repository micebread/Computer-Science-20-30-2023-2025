//Prog: Distance Equation - Methods
//Name: Cyberlit
//Date: Nov 12, 2024
//Desc: Calculating the distance of two user inputed points.


package RiffelCompSci;
public class M4A28_DistEq_Methods 

{
	private int X1, X2, Y1, Y2; //Instance variables
	public double Answer; //Represents the answer for the distance equation
	
	public void Set(int Ho1, int Ho2, int Ve1, int Ve2) //Modifier method
	{
		X1 = Ho1;
		X2 = Ho2;
		Y1 = Ve1;
		Y2 = Ve2;
	}
	
	public void Calculate() //Method that calculates the distance equation
	{
		Answer = Math.sqrt(Math.pow((X2 - X1), 2) + Math.pow((Y2 - Y1), 2)); //operation using the math.pow class for the power of 2, and math.sqrt for the root
	}
	
	public void Print() //Print method
	{
		System.out.println("Distance == " + Math.round(Answer*1000.0)/1000.0); //Stating the distance/answer, rounds up the answer to 3 decimals by multiplying and dividing it by 1000.0
	}
}
