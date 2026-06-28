//Prog: Monopoly Game 
//Name: Mercedes, Samidhri, Angie, Cyberlit 
//Date: Jan , 2025 
//Desc: Monopoly game: kids version simulator 

 
package RiffelCompSci; 
import java.util.*;

public class Monopoly_Game
{ 
	public static void main(String[] args) 
	{  
		String name, piece;  
		int rollOrder;  
		int propertyCounter;
		List<String> players;
		Scanner scanner = new Scanner(System.in);
		Random random = new Random();
		
		class Player  
		{  
			
			@Override  

			public String toString() 
			{  
				return name + " (" + piece + ")";  
			}  
			
		}   

		// Select number of players  
		System.out.print("Enter the number of players (2-4): ");  
		int numPlayers = scanner.nextInt();  
		scanner.nextLine(); // Consume newline character after integer input  

		// Step 2: Get player names and pieces  
		for (int i = 1; i <= numPlayers; i++) 
		{  
			System.out.print("Enter name for Player " + i + ": ");  
			name = scanner.nextLine();  


			System.out.print("Enter piece for " + name + ": ");  
			piece = scanner.nextLine();  
	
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
				rollOrder = random.nextInt(6) + 1; // Dice roll between 1 and 6 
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
			int propertyCost,p1, p2, p3, p4, p5, p6, p7, p8, p9, p10, p11, p12, p13, p14, p15, p16;

			Integer[] Properties = {p1, p2, p3, p4, p5, p6, p7, p8, p9, p10, p11, p12, p13, p14, p15, p16};

			
			if (player.position == 1 || player.position == 2)
			{
				propertyCost = 5;
				
			}
			else if (player.position == 4 || player.position == 5)
			{
				propertyCost = 10;
				
			}
			else if (player.position == 7 || player.position == 8)
			{
				propertyCost = 15;
				
			}
			
			else if (player.position == 10 || player.position == 11)
			{
				propertyCost = 20;
				
			}
			else if (player.position == 13 || player.position == 14)
			{
				propertyCost = 25;
				
			}
			else if (player.position == 16 || player.position == 17)
			{
				propertyCost = 30;
				
			}
			else if (player.position == 19 || player.position == 20)
			{
				propertyCost = 35;
				
			}
			else if (player.position == 22 || player.position == 23)
			{
				propertyCost = 40;
				
			}
			
			if (Properties)
			{
			player.money -= propertyCost;
			}
			else if ()
			{
			
			}
			
			//Other spaces can be handled here (buying properties, paying rent, etc.)  
			break;  
		} 
	}
		
	}  
	// Instance variable
	public int get_money, loose_money, go_to_jail, out_of_jail, properties;
	public String card;
	// Method
	public void card () // generates random ints to simulate a game card with random values
	{
	int a= (int) (Math.random()*4+1);
	switch (a)
	{
	case 1:
	card = "Gained money";
	break;
	case 2:
	card = "Lost Money";
	break;
	case 3:
	card = "Go to Jail";
	break;
	case 4:
	card = "Relased from jail";
	break;
	}
	System.out.print(card);
	}
	public int properties_calculation () // calculates networth at the end on game
	{
	int total = get_money + properties - loose_money;
	return total;
	}
	//then when whoever is coding the number of characters they can just put the method into the code like
	// properties_calculation () instead of copying this code over and over again
	}

}
}
}