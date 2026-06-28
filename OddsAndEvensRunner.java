//Prog: Odds and Evens
//Name: Cyberlit
//Date: Dec 6, 2024
//Desc: Finding which values in an array is even and odd

package RiffelCompSci;
import java.util.Arrays;
public class OddsAndEvensRunner

{
	public static void main( String args[] )
	{
		int[] arrayOne = {2, 4, 6, 8, 10, 12, 14};
		int[] arrayTwo = {1, 2, 3, 4, 5, 6, 7, 8, 9};
		int[] arrayThree = {2, 10, 20, 21, 23, 24, 40, 55, 60 , 61};
		
		System.out.println("Array one - " + Arrays.toString(arrayOne));
		System.out.println("Evens: " + Arrays.toString(OddsAndEvens.getAllEvens(arrayOne)));
		System.out.println("Odds:" + Arrays.toString(OddsAndEvens.getAllOdds(arrayOne)));
		
		System.out.println("\nArray two - " + Arrays.toString(arrayTwo));
		System.out.println("Evens: " + Arrays.toString(OddsAndEvens.getAllEvens(arrayTwo)));
		System.out.println("Odds:" + Arrays.toString(OddsAndEvens.getAllOdds(arrayTwo)));
		
		System.out.println("\nArray three - " + Arrays.toString(arrayThree));
		System.out.println("Evens: " + Arrays.toString(OddsAndEvens.getAllEvens(arrayThree)));
		System.out.println("Odds:" + Arrays.toString(OddsAndEvens.getAllOdds(arrayThree)));
		
	}
}