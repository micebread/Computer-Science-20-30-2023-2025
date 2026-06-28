//Prog: Switch Cases - Methods
//Name: Cyberlit
//Date: Nov 15, 2024
//Desc: My opinion of different icecream flavours

package RiffelCompSci;
public class M4A29_SwitchCases_Methods 
{
	
	private int flavour; //instant variable
	
	public void Set(int number) //modifier method
	{
		flavour = number;
	}
	
	public void Switches()
	{
		switch (flavour) //to switch between cases for different values of the variable
		{
		case 1: //chocolate
			System.out.print("Ah, a classic! But very generic. Chocolate is somewhat good, and somewhat bad. So, it's definitely not my favourite.");
			break; //switch is complete
			
		case 2: //vanilla
			System.out.print("Oh, I love vanilla! The best kind of vanilla is french vanilla- I despise the pure white ones because they have no flavour...");
			break;
			
		case 3: //strawberry
			System.out.print("Good choice! Strawberry is surprisingly underrated, and I don't get how other people would choose chocolate over it.");
			break;
			
		case 4: //cookie dough
			System.out.print("WOW... YOU'RE SO UNIQUE... In my opinion, this flavour is really overrated.");
			break;
			
		case 5: //cookies and cream
			System.out.println("I have mixed feelings about this one. Sometimes the cookies in the cream are too sweet, and I like the taste of what I'm eating to be balanced.");
			System.out.println("Some days, I only want to eat the white part, and in other days, I only want to eat the cookies. You get what I mean?");
			break;
			
		case 6: //bubblegum
			System.out.print("I love bubblegum because it's always good no matter who makes it! Except for those who put ACTUAL gum in the icecream... Seriously, who thought of that?? But anyway, I approve of your favourite!");
			break;
			
		case 7: //birthday cake
			System.out.print("I don't get how this is a flavor. It's literally just vanilla but with extra sugar! My opinion ESPECIALLY applies to cake. But anywho, valid choice!");
			break;
			
		case 8: //mint chocolate chip
			System.out.println("FINALLY! SOMEONE WHO GET'S IT! I swear, people who say mint chocolate chip tastes like toothpaste- has never brushed their teeth before. ");
			System.out.println("THANK YOU FOR BEING ONE OF MANY WHO LIKES THIS FLAVOUR!!!");
			break;
			
		case 9: //rocky road
			System.out.print("...How old are you? 75??");
			break;
			
		case 10: //superhero
			System.out.print("...How old are you? 10??");
			break;
			
		default: //keyword for any int that doesnt fit in any of the cases (any int other than 1-10)
			System.out.print("Pick a valid number from 1-10!");
		}
	}
}