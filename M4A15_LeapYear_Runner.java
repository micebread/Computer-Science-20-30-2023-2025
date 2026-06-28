//Prog: Leap Years
//Name: Cyberlit
//Date: Oct 10, 2024
//Desc: Runner for seeing if a user inputed year is a leap year or not.


package RiffelCompSci;
import java.util.Scanner; //Imports the scanner for user inputs
public class M4A15_LeapYear_Runner 


	{
		public static void main(String[] args) //Main method
		{
		Scanner keyboard = new Scanner(System.in); //Connects the newly created scanner to keyboard
		
		
		//User inputs/methods: instructs the Scanner to return the next int value that is entered.
		System.out.print("\nEnter a year: "); 
		int Year = keyboard.nextInt(); //Method that instructs the Scanner to return the next int value that is entered.   
		int Moduli = (Year%4); //Int variable of the moduli of the year integer by 4.
		System.out.println("\nIs the year " + (Year) + " a leap year?");
		
		
		M4A15_LeapYear_Methods call = new M4A15_LeapYear_Methods(Year, Moduli); // Creates an object from the subclass with the variables from this class in the parameters
		String conditionals = call.Conditionals(); //String variable thats equal to the method in the subclass
		
		System.out.println(conditionals); //Prints out the method
		}
	}