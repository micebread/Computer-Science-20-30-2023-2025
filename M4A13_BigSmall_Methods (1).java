//Prog: Big Small
//Name: Cyberlit
//Date: Oct 4, 2024
//Desc: Methods for finding if user inputed integers are greater or lesser 


package RiffelCompSci;
import java.util.Scanner; //imports the scanner
public class M4A13_BigSmall_Methods


{
	//Making variables accessible throughout the program
    public int Number1;
    public int Number2;
    
    public M4A13_BigSmall_Methods(int x, int y) //Variables x and y are passed down from main class
    {
    	//Makes variables from this class the same as the main class variables
        Number1 = x;
        Number2 = y;
    }

    public String Conditionals() //The method's type is a string so that 
    {
    	//Ifs and else conditionals:
        if (Number1 > Number2) //Checks if Number1 is greater than Number2
        {return "Yes, " + (Number1) + " is greater than " + (Number2) + ".";}
        
        else if (Number1 < Number2) //Checks if Number2 is greater than Number1
        {return "No, " + (Number2) + " is greater than " + (Number1) + ".";} 
        
        else //Checks if conditionals above are neither true, which could only mean if N1 and N2 are equal
        {return "No, " + (Number1) + " is equal to " + (Number2) + ".";}
    }
}