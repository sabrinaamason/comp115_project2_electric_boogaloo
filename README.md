<h1>A (very) simple Dungeon Crawler</h1> 
<h2>Description</h2>
<p>This program uses the Python turtle module to create a small, single-level, dungeon crawler where the player can pick up keys to open doors and collect coins within a time limit.</p>
<br>
<p>In this program, a mixture of functions, for loops, while loops, accumulator algorithms, classes, and key binding were used to implement the gameplay mechanics.</p>
<br>
<h2>Code Overview</h2>
<h3>Classes</h3>
<p>The class used in this game is:</p>
<h4>Info()</h4>
<p> - This class was used to organise and show the player show the player the rules, gold obtained, keys obtained, and win screen.</p>
<h3>Functions</h3>
<p> Functions used in this program are:</p>
<h4>showGold(self) and showKeys(self)</h4>
<p> - These functions write a visible count of the amount of gold and number of keys that have been found respectively.</p>
<h4>showRules(self)</h4>
<p> - This function writes the rules out for the player to see.</p>
<h4>win(self)</h4>
<p> - This function writes out the winning screen.</p>
<h4>drawsquare(x,y,side,color)</h4>
<p> - This function draws a square in a specified location with a chosen side length in a chosen color.</p>
<h4>drawMap()</h4>
<p> - This function looks at the 2D array of myarr and uses the drawsquare(x,y,side,color) function to create a visible map of the dungeon with the different characters in myarr representing different colours of squares.</p>
<h4>up()</h4>
<p> - This function looks at the character in the same column as the player but one row above them and determines if the player can move up by 1 row and does so. If the player moves up onto a key or a coin, this function uses the accumulator algorithm to increase their respective counts.</p>
<h4>down()</h4>
<p> - This function acts the same as up(); however, this looks at the character in the same column as the player but one row below them and determines if the player can move down by 1 row and does so.</p>
<h4>left()</h4>
<p> - This function acts the same as up(); however, this looks at the character in the same row as the player but one column to the left of them and determines if the player can move left by 1 row and does so.</p> 
<h4>right()</h4>
<p> - This function acts the same as up(); however, this looks at the character in the same row as the player but one column to the right of them and determines if the player can move right by 1 row and does so.</p>
<h4>countdown(time)</h4>
<p> - This function starts a countdown. To be perfectly honest, I could not figure out how it works, but it was the only thing that did something even close to what I wanted. </p>
<br>
<h2>Screenshot of the Game</h2>
<img src="sabrinamason_project2_screenshot1.png" alt="Static image of A (very) Simple Dungeon Crawler." title= "A (very) simple Dungeon Crawler" height=300>
<br>
<h2>Running the Program</h2>
<p><ol>
  <li>Clone/download this repository.</li>
  <li>Open the project file <strong>comp115_project2_electric_boogaloo</strong></li>
  <li>Run the program <strong>sabrinamason_project2_main.py</strong></li>  
  <li>A window will open and the game will start. For extra difficulty, click anywhere on the window to start the 2 minute timer.</li>
  <li>Click on the window to close it.</li>
