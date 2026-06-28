//Prog:
//Name:
//Date:
//Desc:

package RiffelCompSci;
import java.util.Scanner; //Imports the scanner
public class M4A23_CompInt_Runner 
{
	public static void main(String[] args) 
	
	{
		Scanner keyboard = new Scanner(System.in); //Creates new Scanner called keyboard
		System.out.println("Enter the principal amount: ");
		int UserPrinc = keyboard.nextInt(); //Returns next int value enter
		
		System.out.println("Enter the annual interest rate in decimal: ");
		double UserAnnu = keyboard.nextDouble();
		
		System.out.println("Enter the number of years: ");
		int UserYear = keyboard.nextInt();
		
		M4A23_CompInt_Methods call = new M4A23_CompInt_Methods(); //Creating new object
		
		call.Set(UserPrinc, UserAnnu, UserYear); //Passing variables to subclass
		call.Loop();
		call.Print();
	}

}
