//Prog: Chatbot - Methods
//Name: Mercedes and Cyberlit
//Date: Nov 22, 2024
//Desc: Takes user inputs from runner class and chooses a response based on the methods

//TODO: try switch and cases instead of conditionals

package RiffelCompSci;
public class chatBot1
{
	
    public String getGreeting() //Greeting method
    {
        return "Hello, let's talk.";
    }
    
    public String getResponse(String statement) //Responses method
    {
        String response; //Represents the response the computer will return to the method
        statement = statement.toLowerCase(); //Changes user input to all lower case (M)
        
        //Response conditionals:
        if (statement.indexOf("no") >= 0) //Checks if no is in statement (C)
        {
            response = "Why so negative?";
        } 
        else if (statement.indexOf("baron") >= 0) 
        { 
        response = "Sounds like an awesome guy";  
        } 
        else if (statement.indexOf("dog") >= 0 //Checks if "dog"/"cat" is in statement (C)
              || statement.indexOf("cat") >= 0)
        {
            response = "Tell me more about your pets!";
        }
        else if (statement.indexOf("favourite") >= 0 //Checks if "favourite"/"favorite" is in statement (C)
        		|| statement.indexOf("favorite") >= 0)
        {
        	response = "That's nice.";
        }
        else if (statement.indexOf("you") >= 0) //Checks if "you"(referring to the computer) is in statement (C)
        {
        	response = "What about me?";
        }
        else if (statement.indexOf("game") >= 0) //Checks if "game" is in statement (C)
        {
        	response = "I love games, tell me more about them!";
        }
        else if (statement.length() < 2) //Checks if statement length is below 2 (C)
        {
        	response = "Please say something.";
        }
        else //Checks if statement includes anything else than the ones above (C)
        {
            response = getRandomResponse();
        }
        return response; //Returns the response
    }

    private String getRandomResponse()
    {
        int ResponsesNum = 5; // Sets this variable to 5
        double random = Math.random(); // Sets the variable random to Math.random() method which picks a random number.
        int whichResponse = (int)(random * ResponsesNum); // Chooses a random number between 0 and 5
        
        String response = ""; 

        // These conditionals checks what value the variable whichResponse is and chooses a response to return back into the method.
        if (whichResponse == 0)
        {
            response = "Interesting, tell me more.";
        }
        else if (whichResponse == 1)
        {
            response = "Hmmm.";
        }
        else if (whichResponse == 2)
        {
            response = "Do you really think so?";
        }
        else if (whichResponse == 3)
        {
            response = "You don't say.";
        }
        // These are the two new responses I added. (M)
        else if (whichResponse == 4)
        { 
        response = "For real?"; 
        } 
        else if (whichResponse == 5) 
        { 
        response = "Woah! O-O"; 
        } 
        return response;
    }


}

