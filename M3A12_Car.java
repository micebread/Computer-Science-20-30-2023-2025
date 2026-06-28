//Prog: Car Methods
//Name: Cyberlit
//Date: Oct 2, 2024
//Desc: Methods for the steps to driving.

package RiffelCompSci;
public class M3A12_Car 

{
	public void StartEngine() //Method 1: Steps to starting your car - The access of the method is public, void is the return type that states what it will return. And 'StartEngine' is the name of the method.
	{
		System.out.print("You are sitting on the driver seat of your car.");
		System.out.print("\nYou turn your keys into the keyhole and the car engine starts running.");
	}
	public void Drive() //Method 2: Steps to driving to a parking lot
	{
		System.out.print("\n\nYou take the wheel and start driving towards down town.");
		System.out.print("\nYou reach the entrance to the Cornwall Shopping Mall parking lot and take a ticket.");
		System.out.print("\nYou drive around the lot and find an empty parking spot to park your car in.");
	}
		public void StopEngine() //Method 3: Steps to stopping your car
	{
		System.out.print("\n\nOnce you've parked your car properly, you take out the car keys and the car engine stops running.");
	}
}
