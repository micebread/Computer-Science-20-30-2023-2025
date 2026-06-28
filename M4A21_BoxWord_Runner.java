//Prog: Box Word
//Name: Cyberlit
//Date: Oct 29, 2024
//Desc: Printing a user inputed word as many times as its length.


package RiffelCompSci;
import java.util.Scanner; //Imports the scanner
public class M4A21_BoxWord_Runner {

	public static void main(String[] args) //Main method
	{
		Scanner keyboard = new Scanner(System.in); //Creates new Scanner called keyboard
		System.out.print("\nEnter a word: ");
		String UserWord = keyboard.next(); //Returns next string value enter
		
		M4A21_BoxWord_Methods call = new M4A21_BoxWord_Methods(); //Creates new object
		call.Set(UserWord); //Passes string from here to the subclass
		call.Loop();
	}

}
