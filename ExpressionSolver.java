//Prog: Expression Solver
//Name: Cyberlit
//Date: Jan , 2025
//Desc:

package RiffelCompSci;
import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;
import static java.lang.Integer.*;
import static java.lang.System.*;

public class ExpressionSolver
{
	//instance variables
	List<String> Expression = new ArrayList<String>();
	public int Result, FirstOp, SecondOp;
	
	
	public void setExpression(List<String> Input)
	{
		Expression = Input; 
	}

	public void DivideMultiply()
	{
		while (Expression.contains("/"))
		{
			FirstOp = Integer.valueOf(Expression.get(Expression.indexOf("/")-1));
			SecondOp = Integer.valueOf(Expression.get(Expression.indexOf("/")+1));
			solveExpression("/", FirstOp, SecondOp);
			Expression.remove(Expression.indexOf("/")-1);
			Expression.remove("/");
		}
	}	
	
	public void solveExpression(String Operator, int Operand1, int Operand2)
	{
		switch (Operator)
		{
			case ("/"):
			{
				Result += Operand1 / Operand2;
				break;
			}
			case ("*"):
			{
				Result += Operand1 * Operand2;
				break;
			}
			case ("+"):
			{
				Result += Operand1 + Operand2;
				break;
			}
			case ("-"):
			{
				Result += Operand1 - Operand2;
				break;
			}
		}
	}
	
	public void Result()
	{
		System.out.println("Result: " + Result);
	}
}