//Prog: String Basics
//Name: Cyberlit
//Date: Sept 19, 2024
//Desc: Extracting movie title from a string variable :v


package RiffelCompSci;
public class M2A5_StringsBasics 

{
	//Main method:
	public static void main(String[]args)
		{
			//String variable:
			String Movietitle = "Director: Fede Alvarez, Movie: Alien: Romulus (2024), Staring: Cailee Apaeny";
			
			System.out.println("\nMovie Title:");
			System.out.println(Movietitle.substring((Movietitle.indexOf("Ali")),((Movietitle.indexOf(", S")))));
			//String methods put together to extract the title of the movie from the string variable.
			//Substring finds the location of two characters and uses them as the start and end of what will be printed out.
			//Indexof finds the first instance of a character. In this case, it's finding the first of "Ali" and ", S".
		}
}