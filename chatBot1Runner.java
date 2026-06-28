//Prog: Chatbot - Methods
//Name: Mercedes and Cyberlit
//Date: Nov 22, 2024
//Desc: Takes user inputs from runner class and chooses a response based on the methods

package RiffelCompSci;
import java.util.Scanner; //Imports scanner
public class chatBot1Runner 
{
public static void main(String[] args)
   {
	Scanner keyboard = new Scanner(System.in); //New scanner called keyboard
	Boolean chatting = true; //boolean for loop
	chatBot1 maggie = new chatBot1(); //Creating new object from subclass
	
	System.out.println(maggie.getGreeting()); //Prints greeting method from subclass
	
//while (chatting == true) //While loop that continues if boolean chatting is true
//	{
//		System.out.print("> ");
//		String Input1 = keyboard.next(); //String that is next thing the user inputs
//		
//		if (Input1.indexOf("bye") >= 0) //checks if the user input contains "bye"
//		{
//			System.out.println("Goodbye, it was nice talking to you. :)");
//			chatting = false; //changes chatting to false, ending the while loop
//		}
//		else //if user input does not contain bye
//		{
//		System.out.println(maggie.getResponse(Input1));
//		
//		}
//	}
	while (chatting == true)
	{
		System.out.print("> ");
		String Input1 = keyboard.next(); //String that is next thing the user inputs
		System.out.println(maggie.getResponse(Input1));
	}
   }
}
