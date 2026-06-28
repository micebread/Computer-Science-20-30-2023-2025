//Prog: Quadratic Equation - Methods
//Name: Cyberlit
//Date: Nov 6, 2024
//Desc: Calculating two outputs for the quadratic equation

package RiffelCompSci;
public class M4A26_QuadEq_Methods 

{
	private double a, b, c; //Instance variables
	private double Answer1, Answer2; //Two possible answers
	
	public void Set(double quadA, double quadB, double quadC) //Modifier method that modifies the instance varaibles
	{
		a = quadA;
		b = quadB;
		c = quadC;
	}
	
	public void Calculate() //Calculate method
	{
		Answer1 =  (b*-1 + ( Math.sqrt( (b*b) - (4*a*c) )))/(2*a); //Operation for the equation where the root is added
		Answer2 =  (b*-1 - ( Math.sqrt( (b*b) - (4*a*c) )))/(2*a); //Operation for the equation where the root is subtracted
	}
	
	public void Print() //Print method
	{
		//Prints out the answers rounded to 2 decimals using the math.round method
		System.out.println("\nAnswer one: " + Math.round(Answer1*100.0)/100.0);
		System.out.println("Answer two: " + Math.round(Answer2*100.0)/100.0);
	}
}
