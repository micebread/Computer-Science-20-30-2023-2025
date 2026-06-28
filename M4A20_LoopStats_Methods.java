//Prog: Loop Stats
//Name:Cyberlit
//Date: Oct 28, 2024
//Desc: The total, evens, and odds of a range of numbers.


package RiffelCompSci;
public class M4A20_LoopStats_Methods 

{
	private int StartNum; private int EndNum; //Instance variable
	public int Even; public int Odd; public int Total; //Variables
	
	public void Set(int UserStart, int UserEnd) //Method that modifies the instance variable to pass the variable from the runner class to methods
	{
		StartNum = UserStart;
		EndNum = UserEnd;
	}
	
	public boolean EvenOdd(int NumHere)
	{
		return (NumHere%2 == 0);
	}
	
	public void Loop()
	{
		for (int RangeStart = StartNum; RangeStart < (EndNum+1) ; RangeStart++)
		{
			System.out.print(RangeStart + (" "));
			Total += RangeStart;
			
			if (EvenOdd(RangeStart))
			{
				Even += 1;
			}
			else
			{
				Odd += 1;
			}
		}
	}
	public void Print()
	{
		System.out.println("\n\nGroup Total: " + (Total));
		System.out.println("Group Evens: " + (Even));
		System.out.println("Group Odds: " + (Odd));
	}
}
