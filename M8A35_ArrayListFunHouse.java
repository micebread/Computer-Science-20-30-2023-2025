//Prog: Array List Funhouse
//Name: Cyberlit
//Date: Dec , 2024
//Desc:

package RiffelCompSci;

import java.util.ArrayList;
import java.util.List;

public class M8A35_ArrayListFunHouse 
{

	public static ArrayList<Integer> getListOfFactors(int number)
	{
		ArrayList<Integer> FacList = new ArrayList<Integer>();
		for (int num = number; num > 1; num--)
		{
			if (num != number && num!= 1 && number%num == 0)
			{
				int factor = number/num;
				FacList.add(factor);
			}
		}
		return FacList;
	}
	
	  public static void keepOnlyCompositeNumbers(List<Integer> nums)
	  {
		  ArrayList<Integer> Composites = new ArrayList<Integer>();
		  
		  for (int factors: nums)
		  {
			  ArrayList<Integer> FactorsFacts = new ArrayList<Integer>();
			  for (int num = 1; num < factors; num++)
				{
					if (num != factors && num!= 1 && factors%num == 0)
					{
						FactorsFacts.add(factors/num);
					}
				}
			  	if (FactorsFacts.size() > 1)
			  	{
			  		Composites.add(factors);
			  	}
		  }
		  System.out.println(Composites);

		  //REDO THIS WHOLE THING STEP BY STEP IDK WHATS GOING ON
	  }
	  
}
