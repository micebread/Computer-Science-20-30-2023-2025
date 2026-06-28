//Prog: Box Word
//Name: Cyberlit
//Date: Oct 29, 2024
//Desc: Printing a user inputed word as many times as its length.


package RiffelCompSci;
public class M4A21_BoxWord_Methods 

{
	private String Userword; //Instance variable
	
	public void Set(String WordHere) //Method that modifies the instance variable to pass the variable from the runner class to methods
	{
		Userword = WordHere;
	}
	
	public void Loop() //Loop method
	{
		int WordLen = Userword.length(); //Integer of the length of the user inputed word
		System.out.println("Your word's length: "+ (WordLen) + "\n"); //Stating the length of the word
		
		for (int BoxWord = 0; BoxWord < WordLen; BoxWord++) //For loop that starts at 0, continues until the number of the word's length, and constantly adds up by 1.
		{
			System.out.println(Userword);
		}
	}
}
