package RiffelCompSci;

public class Test_Loops {

	public static void main(String[] args) 
	{
//		int x = 3;
//		while (x > -1) // prints to 0
//		{
//			System.out.println(x);
//			x = x - 1;
//		}
//		System.out.print("\n");
//		
//		//printing to 0 but for loop
//		for (int y = 3; y > 0; y--)
//		{
//			System.out.println(y);
//		}
//		
//		String message = "Have a 2ong and happy 2ife";
//		int index = 0;
//		
//		while (message.indexOf("2") >= 0)
//		{
//			index = message.indexOf("2");
//			message = message.substring(0, index) + "l" + message.substring(index+1);
//		}
//		System.out.println(message);
//		}
		int var1 = 3;
		int var2 = 2;
		
		while ((var2 !=0) && ((var1 / var2) >=0))
		{
			var1 = var1 +1;
			var2 = var2 = 1;
		}
		System.out.println(var1);
		System.out.println(var2);
	}
}
