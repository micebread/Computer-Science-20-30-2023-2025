//Prog: Nested Loops - Methods
//Name: Cyberlit
//Date: Nov 4, 2024
//Desc: Finding if a seat in a movie theater is occupied

package RiffelCompSci;
import java.util.Random; //Imports random method
public class M4A24_NestedLoops_Methods


{
	private int RowNum; private int SeatNum; //Instance variables
	Random random = new Random(); //Creating new variable for the random method
	
	public void Set(int Rows, int Seats) //Modifier method, modifies the instance variables
	{
		RowNum = Rows;
		SeatNum = Seats;
	}
	
	public boolean Occupied(int NumHere) //boolean method - checking if variable passed to this method is 1 from a random number from 1-2
	{
		return (NumHere == random.nextInt(2)+1); //Returns random number from 1-2
	}
	
	public void Loop()
	{
		System.out.print("\n[ ] = Vacant, [x] = Occupied");
		System.out.println("\nMovie Theater Seatimg Arrangement: ");
		
		for (int Rows = 1; Rows < RowNum+1; Rows++) //for loop that starts at 1, continues until the user inputed number of rows, and constantly increases by 1
		{
			System.out.print("\nRow " + (Rows) + ":  "); 
			
			for (int Seats = 1; Seats < SeatNum+1; Seats++) //for loop starts at 1, continues until the user inputed number if seatsm=, constantly increases by 1
			{
				if (Occupied(Seats)) //Conditional checking if a number from the loop is 1 from a random number from 1-2 using the random method above
				{
					System.out.print("[x] ");
				}
				else //If the number is 2
				{
					System.out.print("[ ] ");
				}
			}
		}
	}
}
