//Prog: Monopoly Game 
//Name: Mercedes, Samidhri, Angie, Cyberlit 
//Date: Jan , 2025 
//Desc: Monopoly game: kids version simulator 

 
package RiffelCompSci; 
import java.util.*;

public class Monopoly_Game1
{ 
	public static void main(String[] args) 
	{  
		Scanner scanner = new Scanner(System.in);
		Random random = new Random();
		
		class Player  
		{  
			String name, piece;  
			int rollOrder;  
			// List to hold players  
			List<String> players = new ArrayList<String>(); 
			
			public Player(String name, String piece)  
			{  
				this.name = name;  
				this.piece = piece;  
				this.rollOrder = 0;  
			}  
			
			@Override  

			public String toString() 
			{  
				return name + " (" + piece + ")";  
			}  
		}   

		// Step 1: Select number of players  
		System.out.print("Enter the number of players (2-4): ");  
		int numPlayers = scanner.nextInt();  
		scanner.nextLine(); // Consume newline character after integer input  

		// Step 2: Get player names and pieces  
		for (int i = 1; i <= numPlayers; i++) 
		{  
			System.out.print("Enter name for Player " + i + ": ");  
			String name = scanner.nextLine();  


			System.out.print("Enter piece for " + name + ": ");  
			String piece = scanner.nextLine();  
	
			// Add player to the list  
			players.add(piece);  
		}  

		// Step 3: Randomize order of players  
		randomizeOrder(players);  

		// Step 4: Display randomized order of players  
		System.out.println("\nRandomized turn order:");  

		for (int i = 0; i < players.size(); i++) 
		{  
			System.out.println((i + 1) + ". " + players.get(i));  
		}  

		// Step 5: Simulate Dice Roll  
		System.out.println("\nRolling dice for each player to determine how far to move...");  

		for (String player : players) 
		{  
			int diceRoll = rollDice();  
			System.out.println(player + " rolled a " + diceRoll);  
		}  
	} 
  
		// Method to randomize player order by rolling dice  
		public static void randomizeOrder(List<String> players) 
		{  
			// Generate random roll for each player  
			for (String player : players) 
			{  
				player.rollOrder = random.nextInt(6) + 1; // Dice roll between 1 and 6 
			}  
			
			// Sort players by their roll order (descending)  
			players.sort(Comparator.comparingInt(player -> -player.rollOrder));
		}  
		
		// Method to simulate a dice roll (1-6)  
		public static int rollDice() 
		{  
			Random random = new Random();  
			return random.nextInt(6) + 1; // Return a random number between 1 and 6  
		}
	}



//-------------------------------------------------------------------------------------------------------------------

boolean gameRunning = true;  

while (gameRunning)
{  

	for (Player player : players)  
	{  
		if (gameRunning)  
		{  
			takeTurn(player);  
			System.out.println(player.name + " now has $" + player.money);  

			if (player.money <= 0)  
			{  
				System.out.println(player.name + " is bankrupt! Game Over.");  
				gameRunning = false;  
				break;  
			}  
		}  
	}  

}   



//Method to handle a player's turn  



public static void takeTurn(Player player)  
{  
//Check if player is in jail  
	if (player.inJail)  
	{  
		System.out.println(player.name + " is in jail.");  
		int diceRoll = rollDice();  
		System.out.println(player.name + " rolled a " + diceRoll);
		
		if (diceRoll == 6)  
		{  
			player.inJail = false;  
			System.out.println(player.name + " rolled a 6 and is out of jail!");  
		}  
		else  
		{  
			System.out.println(player.name + " stays in jail.");  
		}  
		
		return; // Skip movement for players in jail  
	}  

	//Player rolls the dice  
	int diceRoll = rollDice();  
	System.out.println(player.name + " rolled a " + diceRoll);  

	//Move the player and handle space effects  
	player.position = (player.position + diceRoll) % 23; 

	//Check the space they landed on  
	handleSpace(player);  
} 

//Method to handle space effects 
private static void handleSpace(Player player)  
{  
	switch (player.position)  
	{  
		case 0: // Start (or Go space)  
		{
			System.out.println(player.name + " landed on 'Start' and receives $200!");  
			player.money += 200;  
			break;  
		}
		
		case 10: // Go to Jail space  
		{
			System.out.println(player.name + " landed on 'Go to Jail' and is sent to jail.");  
			player.inJail = true;  
			player.position = 30; // Jail position  
			break;  
		} 
		
		case 20: // Free Parking space  
		{ 
			System.out.println(player.name + " landed on 'Free Parking' and receives a $50 bonus!");  
			player.money += 50;  
			break;  
		} 
		
		default: 
		{
			//Other spaces can be handled here (buying properties, paying rent, etc.)  
			break;  
		}  
	}  
}
}
}