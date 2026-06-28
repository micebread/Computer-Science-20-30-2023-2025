//Prog: Adding and Subtracting (Runner)
//Name: Cyberlit
//Date: Oct 9, 2024
//Desc: Methods for adding and subtracting user inputed variables based on which is greater than the other.

package RiffelCompSci;
import java.util.Scanner; //imports the scanner
public class M4A14_AddSubtract_Runner 


{
	public static void main(String[] args) //Main method
	{
	Scanner keyboard = new Scanner(System.in); //Connects the newly created scanner to keyboard
	
	
	//User inputs/methods: instructs the Scanner to return the next int value that is entered.
	System.out.print("\nEnter an integer: "); 
	int x = keyboard.nextInt(); //Method that instructs the Scanner to return the next int value that is entered.   
	
	System.out.print("Enter another integer: ");
	int y = keyboard.nextInt();
	
	
	M4A14_AddSubtract_Methods call = new M4A14_AddSubtract_Methods(x, y); //Creates an object from the subclass with the variables from this class in the parameters
	String conditionals = call.Conditionals(); //String variable thats equal to the method in the subclass
	
	System.out.println(conditionals); //Prints out the method
	}
}