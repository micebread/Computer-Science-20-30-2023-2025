//Prog: Odds and Evens
//Name: Cyberlit
//Date: Dec 6, 2024
//Desc: Finding which values in an array is even and odd


package RiffelCompSci;
public class OddsAndEvens
{
	private static int countEm(int[] Array, boolean Odd)
	{
		int Count = 0;
		for (int Values : Array)
		{
			if (Odd == true && Values%2 != 0)
			{
				Count++;
			}
			else if (Odd == false && Values%2 == 0)
			{
				Count++;
			}
		}
		return Count;
	}
	
	public static int[] getAllEvens(int[] Array)
	{
		int EvensCount = countEm(Array, false);
		int[] NewArray = new int[EvensCount];
		
		int Index = 0; 
		
		for (int Values: Array)
		{
			if (Values%2 == 0)
			{
				NewArray[Index++] = Values;
			}
		}
		
		return NewArray;
	}
	public static int[] getAllOdds(int[] Array)
	{
		int EvensCount = countEm(Array, true);
		int[] NewArray = new int[EvensCount];
		
		int Index = 0; 
		
		for (int Values: Array)
		{
			if (Values%2 == 1)
			{
				NewArray[Index++] = Values;
			}
		}
		
		return NewArray;
	}
}