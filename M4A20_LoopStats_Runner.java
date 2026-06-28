//Prog: Loop Stats
//Name:Cyberlit
//Date: Oct 28, 2024
//Desc: The total, evens, and odds of a range of numbers.


package RiffelCompSci;
import java.util.Scanner;
public class M4A20_LoopStats_Runner

	{
		public static void main(String[] args) //Main method
		{
			Scanner keyboard = new Scanner(System.in); //Creates new Scanner called keyboard
			System.out.print("\nEnter a start number: ");
			int StartNumber = keyboard.nextInt(); //Returns next int value enter
			System.out.print("\nEnter an end number: ");
			int EndNumber = keyboard.nextInt();
			
			M4A20_LoopStats_Methods call = new M4A20_LoopStats_Methods(); //Creating new object
			call.Set(StartNumber, EndNumber);
			call.Loop();
			call.Print();
		}
	}
