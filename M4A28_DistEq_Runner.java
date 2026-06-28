//Prog: Distance Equation - Methods
//Name: Cyberlit
//Date: Nov 12, 2024
//Desc: Calculating the distance of two user inputed points.


package RiffelCompSci;
import java.util.Scanner; //Imports scanner
public class M4A28_DistEq_Runner 
{
	public static void main(String[] args) //Main method
	{
		
		Scanner keyboard = new Scanner(System.in); //Creates a new scanner called keyboard
		
		//User inputed variables
		System.out.print("\nEnter X1: ");
		int X1 = keyboard.nextInt(); //Integer is the next int entered
		
		System.out.print("Enter Y1: ");
		int Y1 = keyboard.nextInt();
		
		System.out.print("Enter X2: ");
		int X2 = keyboard.nextInt();
		
		System.out.print("Enter Y2: ");
		int Y2 = keyboard.nextInt();
		
		
		M4A28_DistEq_Methods call = new M4A28_DistEq_Methods(); //Creates new object
		
		call.Set(X1, X2, Y1, Y2); //Passing user variables to subclass
		call.Calculate();
		call.Print();
	}
}
