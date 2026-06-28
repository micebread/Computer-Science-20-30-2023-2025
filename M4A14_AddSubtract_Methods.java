//Prog: Adding and Subtracting (Methods)
//Name: Cyberlit
//Date: Oct 9, 2024
//Desc: Conditionals for the main class.

package RiffelCompSci;
import java.util.Scanner; //imports the scanner for user made inputs
public class M4A14_AddSubtract_Methods


{
	//Making variables accessible throughout the program
    public double Number1;
    public double Number2;
    
    public M4A14_AddSubtract_Methods(int x, int y) //Class method with the variables from the main class in the parameters
    {
    	//Makes variables from this class equals to the main class variables
        Number1 = x;
        Number2 = y;
    }

    
    public String Conditionals() //String Method
    {
    	//If's and else conditionals:
	    if (Number1 > Number2) //Checks if Number1 is greater than Number2
		{
	    	return (Number1) + " is greater." + "\n" + (Number1) + " - " + (Number2) + " = " + (Number1-Number2);
		}
	    else if (Number1 < Number2) //Checks if Number2 is greater than Number1
		{
	    	return (Number2) + " is greater." + "\n" + (Number2) + " - " + (Number1) + " = " + (Number2-Number1);
		}
	    else  //Checks if conditionals above are neither true, which could only mean if N1 and N2 are equal
		{
	    	return "They are equal." + "\n" + (Number1) + " + " + (Number2) + " = " + (Number1+Number2);
		}
    }
}
