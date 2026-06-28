//Prog: Reverse Raffle Draw
//Name: Cyberlit
//Date: Jan , 2025
//Desc:


package RiffelCompSci;

import java.util.ArrayList;
import java.util.List;
public class M8A37_ReverseRaffleDraw

{
	int ChosenNum;
	String ChosenName;
	public String ChooseName (List<String> Names)
	{
		if (Names.size() < 1)
		{
			ChosenNum = (int)(Math.random()*Names.size());
			ChosenName = Names.get(ChosenNum);
		}
		else
		{
			
		}
		return ChosenName;
	}
}
