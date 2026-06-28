//Prog: Bingo - Methods
//Name: Cyberlit
//Date: Nov 11, 2024
//Desc: Loops to make a bingo card


package RiffelCompSci;
import java.util.Random; //imports random
public class M4A27_Bingo_Methods 

{
	public int B,I,N,G,O;
	Random random = new Random();
	//TODO: MAKE A LIST FROM 1-75
	
	
	public void Loop()
	{
		for(int Bingo = 1; Bingo < 6; Bingo++) //for loop that starts at one, continues to 6, and constantly adds by 1
		{
			//random integers from a range of numbers for BINGO, creates new integer each time the loop loops
			B = random.nextInt(15); //1-15
			I = random.nextInt(15)+16; //16-31
			N = random.nextInt(15)+31;
			G = random.nextInt(15)+46;
			O = random.nextInt(15)+61;
			
			if (Bingo == 3) //checks if loop is on the third loop
				{
					System.out.println( B + "\t" + I + "\t" + "FREE" + "\t" + G + "\t" + O ); //prints a row of the bingo numbers, changes the N number to a free space
					//TODO: MAKE A LOOP THAT ADDS THE NUMBERS TO THE LIST AND USE A DIFFERENT NUMBER THE NEXT TIME THE LOOP LOOPS
				}
			else //conditional for the other row of numbers
				System.out.println( B + "\t" + I + "\t" + N + "\t" + G + "\t" + O );	
		}
	}
	
	public void Print() //Print method
	{
		System.out.print("B\tI\tN\tG\tO\n"); //Bingo letters row
	}
}
