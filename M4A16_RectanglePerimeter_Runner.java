//Prog: Rectangle Perimeter Runner
//Name: Cyberlit
//Date: Oct 19, 2024
//Desc: Perimeter of two user inputed integers


package RiffelCompSci;
import java.util.Scanner; //Imports the scanner for user inputs
public class M4A16_RectanglePerimeter_Runner 
{
	public static void main(String[] args) //Main method
	{
		Scanner keyboard = new Scanner(System.in); //Creates new Scanner called keyboard
		int Continue = 0; //Variable for the loop
		
		while (Continue == 0) //Forever loop
		{
			//User inputs:
			System.out.print("\nLength: ");
			int Length = keyboard.nextInt(); //Returns next int value enter
			
			System.out.print("Width: ");
			int Width = keyboard.nextInt();
			
			M4A16_RectanglePerimeter call = new M4A16_RectanglePerimeter(); //Creates object from the subclass
			
			//Methods from subclass
			call.Set(Length, Width); //Passes the variables from this class to the subclass
			call.Calculate();
			call.Print();
			
			System.out.print("Would you like to try again?(0 to continue, 1 to stop): ");
			Continue = keyboard.nextInt();
			if (Continue != 0) //Conditonal - not equal to
				System.out.println(""); //While loop ends here as the variable Continue is not 0.
		}
	}
}
