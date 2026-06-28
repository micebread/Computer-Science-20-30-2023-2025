//Prog: Movie Title (Resubmit)
//Name: Cyberlit
//Date: Oct 3, 2024
//Desc: Extracting the movie title from a sentence

package RiffelCompSci;

public class M2A5_StringBasics1_Resubmit 
{
	public static void main(String[] args) //Main method
	{
		//The string variable in which I'm extracting the movie title from
		String Movietitle = "Director: Fede Alvarez, Movie: Alien: Romulus (2024), Staring: Cailee Apaeny";
		
		int Titlestart = Movietitle.indexOf("Ali"); //Finding the index of the start of the string I want to extract
		int Titleend = Movietitle.length() - Movietitle.indexOf("Ali"); //Subtracting the index of the start of the string I want to extract from the length of the whole string, to find the end point
		System.out.println(Movietitle.substring(Titlestart, Titleend)); //Using substring with the index numbers of the start and end point of the part of the string I'm extracting
	}
}
