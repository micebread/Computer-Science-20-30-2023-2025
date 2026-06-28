//Prog: Roman Numerals
//Name: Cyberlit
//Date: Dec 6, 2024
//Desc: Converting numbers to roman numerals

package RiffelCompSci;
public class RomanNumeral
{
	private String roman = ""; //String variable for the roman

	private final static int[] NUMBERS= {1000,900,500,400,100,90, 50,40,10,9,5,4,1}; //Array list of all the numbers
	private final static String[] LETTERS = {"M","CM","D","CD","C","XC","L","XL","X","IX","V","IV","I"}; //Array list of roman numerals


	public RomanNumeral(int orig) //Method that converts the number to its roman numeral using the original number from the runner class
	{
		for (int x = 0; x < NUMBERS.length; x++) //for loop that starts at x, continues until the length of the numbers array list, and adds by 1 each loop
		{
			while (orig >= NUMBERS[x]) //while loop that loops while the original number is greater than or equal to the index of the numbers array
			{
				roman += LETTERS[x]; //Adding the numerals to the roman string using the for loop int for the index
				orig -= NUMBERS[x]; //Subtracting numbers in the numbers array from the original number
			}
		}
	}

	public String toString() //String method to return the roman variable
	{
		return roman + "\n";
	}
	
}