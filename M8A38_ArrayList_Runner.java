//Prog: Arraylist From an Array
//Name: Cyberlit
//Date: Dec 18, 2024
//Desc: Filling an array list with values from an array

package RiffelCompSci;
import java.util.Arrays; //Imports the array class
public class M8A38_ArrayList_Runner 
{
	public static void main(String[] args) 
	{
		M8A34_Lists fill = new M8A34_Lists(); //New object called fill
		
		String[] mainArray = {"Sam", "Jessica", "Mark", "Alexis"}; //String array that will be added to the list
		
		//Calling the methods from the methods class
		fill.setList(mainArray); //Passing this array to the methods class
		fill.fillList(); 
		
		System.out.println("\nArray of names - " + Arrays.toString(mainArray)); //Prints the array using the toString method
		System.out.print("List of the names in an array list - " + fill.printList()); //Prints the array list
	}

}
