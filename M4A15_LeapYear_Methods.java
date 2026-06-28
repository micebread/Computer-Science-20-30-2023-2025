//Prog: Leap Years
//Name: Cyberlit
//Date: Oct 10, 2024
//Desc: Methods for seeing if a user inputed year is a leap year or not.

package RiffelCompSci;
public class M4A15_LeapYear_Methods 


{
	//Making variables accessible throughout the program
    public int YearNum;
    public int ResultNum;
    
    public M4A15_LeapYear_Methods(int Year, int Moduli) //Class method with the variables from the main class in the parameters
    {
    	//Makes variables from this class equals to the main class variables
        YearNum = Year;
        ResultNum = Moduli;
    }
    
    
    public String Conditionals()//String Method
    {
    	//If's and else conditionals:
    	if ((YearNum%400) != 0 ||  ResultNum > 0) //Checks if the moduli for yearnum by 400 is not equal to 0, or if the resultnum (which is the moduli for the year by 4) is over 0.
    	{
    		return ("No, " + (YearNum) + " is not a leap year.");
    	}
    	else //Checks if the resultnumber is 0.
	    {
	    	return "Yes, " + (YearNum) + " is a leap year.";
	    }
    } 
}