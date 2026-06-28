//Prog: Expression Solver
//Name: Cyberlit
//Date: Jan , 2025
//Desc:

package RiffelCompSci;
import java.util.ArrayList;
import java.util.Scanner;
import static java.lang.Integer.*;
import static java.lang.System.*;

public class ExpressionSolverRunner
{
	public static void main( String args[] )
	{
		ArrayList<String> OpsList = new ArrayList<String>();
		
		Scanner keyboard = new Scanner(System.in);
		ExpressionSolver Solve = new ExpressionSolver();
		
		System.out.print("Enter an expression (* for multiplication and / for division): ");
		String Expression = keyboard.nextLine();
		
		
		for (String NumOrOp: Expression.split(" ")) //NOTE: Searched up .split
		{
			OpsList.add(NumOrOp);
		}
		
		System.out.println(OpsList + "\n");
		
		Solve.setExpression(OpsList);
		Solve.DivideMultiply();
		Solve.Result();

	}
}