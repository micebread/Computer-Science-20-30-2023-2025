//Prog: Roman Numerals
//Name: Cyberlit
//Date: Dec 6, 2024
//Desc: Converting numbers to roman numerals

package RiffelCompSci;
import static java.lang.System.*; //imports lang system (already in the pre-made program)
import java.util.Scanner; //imports scanner class
public class RomanNumeralRunner
{
	public static void main( String args[] )
	{
		Scanner keyboard = new Scanner(System.in); //New scanner called keyboard
		
		//User input test
		out.print("Enter a number: ");
		int UserNum = keyboard.nextInt(); //Int that is next integer entered by the user
		RomanNumeral test = new RomanNumeral(UserNum); //Creating new object with the user input
		out.println(UserNum + " is " + test.toString()); //Stating the roman numeral for the number using the toString method from the methods class
		
		//number to roman numeral tests
		test = new RomanNumeral(10); //Creating new object with the new number
		out.println("10 is " + test.toString()); //Stating the roman numeral for the number using the toString method from the methods class
		
		test = new RomanNumeral(100);
		out.println("100 is " + test.toString());

		test = new RomanNumeral(1000);
		out.println("1000 is " + test.toString());

		test = new RomanNumeral(2500);
		out.println("2500 is " + test.toString());

		test = new RomanNumeral(1500);
		out.println("1500 is " + test.toString());

		test = new RomanNumeral(23);
		out.println("23 is " + test.toString());

		test = new RomanNumeral(38);
		out.println("38 is " + test.toString());

		test = new RomanNumeral(49);
		out.println("49 is " + test.toString());
	}
}