//Prog: String Basics2
//Name: Cyberlit
//Date: Sept 19, 2024
//Desc: Removing and replacing words in string variables using methods.


package RiffelCompSci;
public class M2A6_StringBasics2 

{
	//Main method:
	public static void main(String[]args)
	
	{
		//String variables:
		String message1 = "I am very happy! ";
		String target1 = "very"; //word that is going to be removed
		
		String message2 = "That was great - lol.";
		String target2 = "lol"; //word that is going to be replaced
		String replacement = "laugh out loud."; //replacement for lol
		
		System.out.println("\n");
		System.out.println((message1.substring(0,(message1.indexOf(target1))))+(message1.substring(message1.indexOf("h"),(message1.length()))));
		//First substring finds the start of message1, and ends at the index of target1("very").
		//Second substring finds the index of "h" as the start, and uses the length of message1 (same index for end of message1) as the end.
		
		System.out.println(message2.substring(0,(message2.indexOf(target2)))+(replacement));
		//Substring finds the start of message2, and ends at the index of target2("lol")
		//The string variable replacement ("laugh out loud") is added after.
		
		System.out.println(message1.substring(0,(message1.indexOf(target1))));
		
	}
}
