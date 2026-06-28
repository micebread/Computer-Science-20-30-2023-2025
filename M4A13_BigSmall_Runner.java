//Prog: Big Small
//Name: Cyberlit
//Date: Oct 4, 2024
//Desc: Methods for finding if user inputed integers are greater or lesser 


package RiffelCompSci;
import java.util.Scanner; //imports the scanner
public class M4A13_BigSmall_Runner

{
	public static void main(String[] args) //Main method
	{
	Scanner keyboard = new Scanner(System.in); ////Connects the newly created scanner to keyboard
	
	//User inputs/methods: instructs the Scanner to return the next int value that is entered.
	System.out.print("\nEnter an integer: ");
	int x = keyboard.nextInt();
	System.out.print("Enter another integer: ");
	int y = keyboard.nextInt();
	System.out.println("\nIs " + (x) + " greater than " + (y) + "?");
	
	
	M4A13_BigSmall_Methods call = new M4A13_BigSmall_Methods(x, y);
	String conditionals = call.Conditionals();
	
	System.out.println(conditionals);
	}
}
