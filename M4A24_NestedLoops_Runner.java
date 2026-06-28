//Prog: Nested Loops - Runner
//Name: Cyberlit
//Date: Nov 4, 2024
//Desc: Finding if a seat in a movie theater is occupied

package RiffelCompSci;
import java.util.Scanner; //Imports the scanner
public class M4A24_NestedLoops_Runner 

{
	public static void main(String[] args) 
	{
		Scanner keyboard = new Scanner(System.in); //Creates new Scanner called keyboard
		
		System.out.print("\nEnter the number of rows: ");
		int Rows = keyboard.nextInt(); //Returns next int value enter - represents the number of rows
		
		System.out.print("Enter the number of seats in each row: ");
		int Seats = keyboard.nextInt(); //represents the seats per row
		
		M4A24_NestedLoops_Methods call = new M4A24_NestedLoops_Methods(); //Creates new object
		
		call.Set(Rows, Seats); //Passes row and seat integers to subclass
		call.Loop();
	}

}
