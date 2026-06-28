//Prog: Array List Funhouse
//Name: Cyberlit
//Date: Dec , 2024
//Desc:

package RiffelCompSci;
import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;
public class M8A35_ArrayListFunHouse_Runner 
{

	public static void main(String[] args) 
	{
		ArrayList<Integer> List = new ArrayList<Integer>();
		Scanner keyboard = new Scanner(System.in);
		
		
		System.out.print("Enter a number: ");
		int UserNum = keyboard.nextInt();
		
		List = M8A35_ArrayListFunHouse.getListOfFactors(UserNum);
		System.out.println("Factors of " + UserNum + " excluding 1 and itself: " + List);
		
		M8A35_ArrayListFunHouse.keepOnlyCompositeNumbers(List);
	
	}

}
