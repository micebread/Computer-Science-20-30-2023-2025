//Prog: Quadratic Equation - Runner
//Name: Cyberlit
//Date: Nov 6, 2024
//Desc: Calculating two outputs for the quadratic equation

package RiffelCompSci;
import java.util.Scanner; //Imports scanner
public class M4A26_QuadEq_Runner {

	public static void main(String[] args) //Main method
	{
		Scanner keyboard = new Scanner(System.in); //Creating new scanner called keyboard
		
		//User inputs for variables in the quad equation:
		System.out.print("\nEnter value a: ");
		double a = keyboard.nextInt();
		
		System.out.print("Enter value b: ");
		double b = keyboard.nextInt();
		
		System.out.print("Enter value c: ");
		double c = keyboard.nextInt();
		
		
		M4A26_QuadEq_Methods call = new M4A26_QuadEq_Methods(); //Creating new object
		call.Set(a, b, c); //passes these variables to subclass
		call.Calculate();
		call.Print();
	}

}
