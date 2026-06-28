

package RiffelCompSci;

import java.awt.Color;
import java.awt.Container;
import java.awt.Font;
import java.awt.event.ActionListener;

import javax.swing.JFrame;
import javax.swing.JLabel;
import javax.swing.JPanel;

public class kidsMonopolyMethods 

{
	JFrame window;
//	Font titleFont = new Font("Courier", Font.PLAIN, 50);
	JPanel titlePanel, namesPanel, startButtonPanel, mainTextPanel;
	JLabel titleLabel, titleNames, titleButton, mainTextArea;
	Container con;
	
	Font titleFont = new Font("Elephant", Font.PLAIN, 120);
	Font namesFont = new Font("Times New Roman", Font.PLAIN, 30);
	Font buttonFont = new Font("Times New Roman", Font.PLAIN, 40);
	
	public void titleScreen()
	{	
		window = new JFrame();
		window.setResizable(true);
		window.setSize(1920, 1080);
		window.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
		window.getContentPane().setBackground(Color.black);
		window.setLayout(null);
		window.setTitle("Monopoly: Kids Version");
		window.setVisible(true);
		con = window.getContentPane();
		
		titlePanel = new JPanel();
		titlePanel.setBounds(425, 200, 1000, 180);
		titlePanel.setBackground(Color.red);
		
		titleLabel = new JLabel("Kids Monopoly");
		titleLabel.setForeground(Color.white);
		titleLabel.setFont(titleFont);
		
		namesPanel = new JPanel();
		namesPanel.setBounds(620, 380, 600, 100);
		namesPanel.setBackground(Color.pink);
		
		titleNames = new JLabel("Made by: Angie, Samidhri, Mercedes, Cyberlit!");
		titleNames.setForeground(Color.white);
		titleNames.setFont(namesFont);

		startButtonPanel = new JPanel();
		startButtonPanel.setBounds(350, 370, 100, 50 );
		startButtonPanel.setBackground(Color.pink);
		
		titleButton = new JLabel("PLAY");
		titleButton.setForeground(Color.white);
		titleButton.setFont(buttonFont);
		
		titlePanel.add(titleLabel);
		namesPanel.add(titleNames);
		startButtonPanel.add(titleButton);
		con.add(titlePanel);
		con.add(namesPanel);
		con.add(startButtonPanel);	
	}
	public void gameStart()
	{
		titlePanel.setVisible(false);
		startButtonPanel.setVisible(false);
		
		mainTextPanel = new JPanel();
		mainTextPanel.setBounds(100, 100, 600, 250);
		mainTextPanel.setBackground(Color.black);
		con.add(mainTextPanel);
		
		mainTextArea = new JLabel();
		mainTextArea.setBounds(100, 100, 600, 250);
		mainTextArea.setBackground(Color.pink);
		mainTextArea.setForeground(Color.white);
		mainTextArea.setFont(namesFont);
		
		mainTextPanel.add(mainTextArea);
		
	}

}
