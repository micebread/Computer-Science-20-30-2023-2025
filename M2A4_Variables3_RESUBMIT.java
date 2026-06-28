//Prog: Variables 3
//Name: Cyberlit
//Date: Sept 22, 2024
//Desc: Amount of chicken wings I can buy.

package RiffelCompSci;

public class M2A4_Variables3_RESUBMIT
{
	//Main method:
		public static void main(String[]args)
		{
			//Integer variables:
			double money = 475; //represents the money we have
			double cost = 75; //represents the cost of each wing
			
			System.out.println("\nThe number of chicken wings I could buy if I had $4.75 and each wing is $0.75 is "+((int)(money/cost))+".");
			//String and operation where the variables money and cost are divided to find the WHOLE number of wings I could buy.
			//If they were double variables, the result would be 6.333... and you can't buy a part of a wing.
		}
}

