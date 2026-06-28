//Prog: Switch Cases - Methods
//Name: Cyberlit
//Date: Nov 15, 2024
//Desc: My opinion of different icecream flavours

package RiffelCompSci;
import java.util.Scanner; //imports scanner
public class M4A29_SwitchCases_Runner 
{
	public static void main(String[] args) 
	{
		Scanner keyboard = new Scanner(System.in); //creates new scanner called keyboard
		System.out.println("\nWhat's your favourite icecream flavour?\n\nOPTIONS:");
		System.out.println("1. Chocolate | 2. Vanilla | 3. Strawberry | 4. Cookie Dough | 5. Cookies and Cream \n6. Bubblegum | 7. Birthday Cake | 8. Mint Chocolate Chip | 9. Rocky Road | 10. Superhero ");
		System.out.print("\nEnter Number: ");
		int Flavor = keyboard.nextInt(); //variable that is the next thing the user enters
		
		M4A29_SwitchCases_Methods Icecream = new M4A29_SwitchCases_Methods(); //Makes a new objects from the subclass
		Icecream.Set(Flavor); //passes variable to subclass
		Icecream.Switches();
	}
	
	
}
