//Prog: Car Runner
//Name: Cyberlit
//Date: Oct 2, 2024
//Desc: Calling the methods from the sub class (M3A12_Car)

package RiffelCompSci;
public class M3A12_CarRunner

{
	public static void main(String[]args) //Main method
	{
		M3A12_Car call = new M3A12_Car(); //Creates an object from the 'M3A12_Car class. 'call' stores the object.
		// Calling the methods
		call.StartEngine(); 
		call.Drive(); 
		call.StopEngine();
	}
}