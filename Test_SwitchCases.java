package RiffelCompSci;

public class Test_SwitchCases {

	public static void main(String[] args) 
	{
		int day = 10;
		switch (day)
		{
		case 1:
			System.out.print("Sunday");
			break;
		case 2:
			System.out.print("Monday");
			break;
		case 3:
			System.out.print("Tuedsay");
			break;
		case 4:
			System.out.print("wed");
			break;
		case 5:
			System.out.print("thur");
			break;
		case 6:
			System.out.print("Sat");
			break;
		default:
			System.out.print("pick: ");
		}
	}

}
