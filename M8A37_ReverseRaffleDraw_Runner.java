//Prog: Reverse Raffle Draw
//Name: Cyberlit
//Date: Jan , 2025
//Desc:

package RiffelCompSci;
import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;

public class M8A37_ReverseRaffleDraw_Runner
{
	public static void main(String[] args) throws InterruptedException //An exception which is thrown when the code is sleeping (needed for thread.sleep to work)
	{
		List<String> Names = new ArrayList<String>();
		Scanner keyboard = new Scanner(System.in);
		M8A37_ReverseRaffleDraw call = new M8A37_ReverseRaffleDraw();
		
		System.out.println("\nWelcome to Raffle Draw! Enter 10 names which will be drawn from a hat, the last will be the raffle winner!");
		System.out.print("How many names will you enter?: ");
		int Amount = keyboard.nextInt();
		
		for (int x = 1; x < Amount + 1; x++)
		{
			System.out.print("Enter name " + (x) + ": ");
			String Name = keyboard.next();
			Names.add(Name);
		}
			System.out.println("\nYour 10 Names in the hat: " + (Names));
		
			
			Thread.sleep(800);
			
			for (int x = 0; x < Names.size() + 1 ; x++)
			{
				System.out.print("\n> Drawing a name from the hat");
				for (int sleep = 0; sleep < 3; sleep++)
				{
					System.out.print(".");
					Thread.sleep(1000); //Pauses the code execution for 1000 milliseconds (1 second) looped 3 times (3 dots)
				}
				String ChosenName = call.ChooseName(Names);
				System.out.println(ChosenName + " was chosen!");
			}
	}

}
