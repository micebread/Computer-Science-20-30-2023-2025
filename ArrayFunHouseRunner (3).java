//Prog: Array Fun House
//Name: Cyberlit
//Date: Nov 12, 2024
//Desc: The sum of a range of numbers, the count of a specific number, and removing that number in an array

package RiffelCompSci;
import java.util.Arrays; //imports Arrays class
public class ArrayFunHouseRunner

{
	public static void main( String args[] ) //main method
	{
		int[] one = {7, 4, 10, 0, 1, 7, 6, 5, 3, 2, 9, 7}; //first array

		System.out.println("\nFirst array: " + Arrays.toString(one)); //prints the array as a string
		System.out.println("Sum of spots 3-6  =  " + ArrayFunHouse.getSum(one,3,6)); //Sum of index 3-6 using the getSum method in methods class
		System.out.println("Sum of spots 2-9  =  " + ArrayFunHouse.getSum(one,2,9));
		System.out.println("# of 4s  =  " + ArrayFunHouse.getCount(one,4)); //The amount of 4's in the array using the getCount method in methods class
		System.out.println("# of 9s  =  " + ArrayFunHouse.getCount(one,9));
		System.out.println("# of 7s  =  " + ArrayFunHouse.getCount(one,7));
		System.out.print("New array without the 7s = " + ArrayFunHouse.removeVal(one, 7))); //Printing the array without 7s using the removeVal method in methods class - printed as a string
		System.out.println("\n# of 7s  =  " + ArrayFunHouse.getCount(ArrayFunHouse.removeVal(one,7) , 7)); //Restating the number of 7s which should now be 0, using the method returned from the removeVal method
		
		//Same code as above for a different array
		int[] two = {7, 4, 2, 7, 3, 4, 6, 7, 8, 9, 7, 0, 10, 7, 0, 1, 7, 6, 5, 7, 3, 2, 7, 9, 9, 8,7};
		System.out.println("\n");
		System.out.println("Second array: " + Arrays.toString(two));
		System.out.println("Sum of spots 3-6  =  " + ArrayFunHouse.getSum(two,3,16));
		System.out.println("Sum of spots 2-9  =  " + ArrayFunHouse.getSum(two,2,9));
		System.out.println("# of 4s  =  " + ArrayFunHouse.getCount(two,4));
		System.out.println("# of 9s  =  " + ArrayFunHouse.getCount(two,9));
		System.out.println("# of 7s  =  " + ArrayFunHouse.getCount(two,7));
		System.out.print("New array without the 7s = " + Arrays.toString(ArrayFunHouse.removeVal(two, 7)));
		System.out.println("\n# of 7s  =  " + ArrayFunHouse.getCount(ArrayFunHouse.removeVal(two,7) , 7));
		}
}
