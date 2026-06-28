package RiffelCompSci;
import java.util.*;
public class arraylisttest {

	public static void main(String[] args) 
	{
		List<Integer> List = new ArrayList<Integer>();
		System.out.println(List.size());
		
		List<String> Names = new ArrayList<String>();
		Names.add("Drr");
		System.out.println(Names);
		Names.add("Dgg");
		System.out.println(Names);
		Names.add("Df");
		System.out.println(Names);
		System.out.println(Names.size());
		
		List List2 = new ArrayList();
		
		List2.add(new Integer(2));
		System.out.println(List2);
		List2.add(new Integer(2));
		System.out.println(List2);
		List2.add(new Integer(2));
		System.out.println(List2);
		List2.add(1);
		System.out.println(List2);
		
		System.out.println(Names.get(0));
		System.out.println(Names.get(2));
		Names.set(1, "el juano");
		System.out.println(Names);
		Names.remove(1);
		System.out.println(Names);
		
		
		
	}

}
