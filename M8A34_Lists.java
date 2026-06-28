//Prog: Arraylist From an Array
//Name: Cyberlit
//Date: Dec 18, 2024
//Desc: Filling an array list with values from an array

package RiffelCompSci;
import java.util.*; //imports lang system

public class M8A34_Lists
{
	String[] Array; //Empty string array for the list from the runner class
	List<String> NamesList = new ArrayList<String>(); //New empty string array list
	
	
	public void setList(String[] mainArray) //Method instantiating the array from the runner class
	{
		Array = mainArray; //String array from this class is equal to the array from the runner class
	}
	
	public void fillList() //Method that fills the array list with the values from the runner class array
	{
		for (int x = 0; x < Array.length; x++) //for loop that starts at 0, continues until the length of the runner class array, and adds by 1
		{
		NamesList.add(Array[x]); //Adding values (which is the index using the for loop) from the runner class array to this array list
		}
	}

	public String printList() //Method that prints the array list
	{
		return NamesList + "\n"; //returns the arraylist
	}
}
