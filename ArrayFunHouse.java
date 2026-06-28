//Prog: Array Fun House
//Name: Cyberlit
//Date: Nov 12, 2024
//Desc: The sum of a range of numbers, the count of a specific number, and removing that number in an array

package RiffelCompSci;
public class ArrayFunHouse

{
	public static int getSum(int[] numArray, int start, int stop) //getSum() will return the sum of the numbers from start to stop, not including stop
	{
		int Total = 0; //Represents the total/sum
		for (int Sum = start; Sum < stop+1; Sum++) //For loop that starts at whatever start in the parameters is, continues until stop integer, and continuously increases by 1
		{
			Total += numArray[Sum]; //The values of the indexes of the Sum loop, is added to the total
		}
		return Total; //Returns the sum of the range of numbers
	}

	public static int getCount(int[] numArray, int val) //getCount() will return number of times val is present
	{
		int Total = 0; //Represents the total of times the val is present in the array
		for (int values: numArray) //For-each loop, values representing each value in the array
		{
			if (values == val) //if any value in the for-each loop is val,
			{
				Total++; //The total is increased by 1
			}
		}
		return Total; //Returns the total of vals
	}

	public static int[] removeVal(int[] numArray, int val) //Method for removing the val from the array
	{
		int Count = 0; //Represents the number of times val is present in the array
		for (int values : numArray)
		{
			if (values == val)
			{
				Count++;
			}
		}
		//Code above is the same as the code in the getCount method - finding number of vals in array
		
		int[] newarray = new int[numArray.length - Count]; //Creating new array using the length of the original array, subtracting the number of vals
		int Index = 0; //Represents the index for the new array 
		
		for (int values: numArray) //For-each loop, representing each value in the original array
		{
			if (values != val) //Conditional checking if any of the values is not equal to the val we are removing
			{
			newarray[Index++] = values; //changing the values in the new array (because they were using the values of the original array)
			//In which the index increases by 1 each time the for-each loop loops, and each value is equal to the values in the for-each loop
			//Skips over every val, changing them all to 0, however, since the new array is the length of the original array subtracted by the count of the vals, all of the vals that are 0 are removed from the new array
			}
		}
		return newarray; //returns the new array
	}
}