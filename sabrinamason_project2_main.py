'''A simple gold-gathering dungeon crawler'''


import turtle

wn = turtle.Screen()
wn.bgcolor('black')

class Info():
    def __init__(self):
        self.gold = coins
        self.keys = keys
        self.gold = turtle.Turtle()
        self.gold.color('white')
        self.keys = turtle.Turtle()
        self.keys.color('white')
        self.rules = turtle.Turtle()
        self.rules.color('white')

    def showGold(self):
        global coins
        self.gold.clear()
        mssg = 'Gold: %s' %(coins)
        self.gold.teleport(-30, -240)
        self.gold.write(mssg, font='courier')
        self.gold.hideturtle()
        

    def showKeys(self):
        global keys
        self.keys.clear()
        mssg = 'Keys: %s' %(keys)
        self.keys.teleport(-30, -220)
        self.keys.write(mssg, font='courier',)
        self.keys.hideturtle()

    def showRules(self):
        mssgs = ['Controls: W,A,S,D',
        'Objective: Make it to the green square in the alloted time while collecting gold.','Blue = player'
        ,'White = key'
        ,'Purple = door'
        ,'Yellow = gold']
        x=-370
        y=300
        for line in mssgs:
            self.rules.teleport(x,y)
            self.rules.write(line, font=('courier'))
            y -= 20
        self.rules.hideturtle()

    def win(self):
        mssg = ('Congratulations!','You got to the ladder in time!','Gold collected: %s' %(coins))
        turtle.clear()
        self.gold.clear()
        self.rules.clear()
        self.keys.clear()
        t.clear()
        y=75
        for line in mssg:
            turtle.color('white')
            turtle.teleport(-100,y)
            turtle.write(line, font=('Courier', 12))
            y -= 40


        


keys = 0
coins = 0
myarr =[] 
col = 1
row = 3
turtle.hideturtle()

'''Opening the map file''' #following 'dungeon Crawler Overworld' tutorial: ttps://workshops.hackclub.com/dungeon_crawler/
f = open('map.txt', 'r') 

while(True):
    tempLine = f.readline()

    if tempLine =='': 
        break

    temparr = []   
    for t in tempLine:
        temparr.append(t)
    myarr.append(temparr) # creates a 2 dimensional array.

def drawsquare(x,y,side,color):
    turtle.up()
    turtle.goto(x,y)
    if (not color == 'none'):
        turtle.color(color)
        turtle.begin_fill()
        for x in range(4):
            turtle.forward(side)
            turtle.right(90)
        turtle.end_fill()

f.close()

'''I hope you are into cartography'''
def drawMap():
    '''Draws the map of the dungeon'''
    x = -120
    y = 60
    originalX = -382
    side = 10

    turtle.tracer(0,0)
    for arr in myarr:
        for value in arr:
            if (value == '0'):
                drawsquare(x,y,side, 'grey')
            elif (value == '1'):
                drawsquare(x,y,side, 'blue')
            elif (value == '2'):
                drawsquare(x,y,side, 'brown')
            elif (value == 'C'):
                drawsquare(x,y,side, 'yellow')
            elif (value == 'D'):
                drawsquare(x,y,side, 'purple')   
            elif (value == 'K'):
                drawsquare(x,y,side, 'white') 
            elif (value == 'F'):
                drawsquare(x,y,side, 'green')
            elif (value == '\n'):
                drawsquare(x,y,side, 'none')
            else:
                drawsquare(x,y,side, 'black')
            x+=side
        y-=side
        x = originalX
    turtle.update()
drawMap()


'''I like to move it move it, I like to move it move it, I like to MOVE IT (unless there is a wall)'''

def up():
    '''For moving up'''
    global myarr
    global row
    global col
    global coins
    global keys
    if (myarr[row-1][col] == '0' or myarr [row-1][col] == 'C' or myarr [row-1][col] == 'K' or myarr [row-1][col] == 'D' or myarr [row-1][col] == 'F'):  # if moving up in an option, then it is done and current (previous) spot becomes empty.
        if myarr [row-1][col] == 'C':
            coins += 1
            game.showGold()
        elif myarr [row-1][col] == 'K':
            keys += 1
            game.showKeys()
        
        if myarr [row-1][col] == 'D':
            if keys == 1:
                myarr[row][col] = '0'
                row-=1
                myarr[row][col] ='1'
        elif myarr [row-1][col] == 'F':
            return game.win()
        else:
            myarr[row][col] = '0'
            row-=1
            myarr[row][col] ='1'
    turtle.clear()
    drawMap() # screen is cleared and the map is redrawn.

def down():
    'For moving down.'
    global myarr
    global row
    global col
    global coins
    global keys
    if (myarr[row+1][col] == '0'or myarr [row+1][col] == 'C' or myarr [row+1][col] == 'K' or myarr [row+1][col] == 'D' or myarr [row+1][col] == 'F'):
        if myarr [row+1][col] == 'C':
            coins += 1
            game.showGold()
        elif myarr [row+1][col] == 'K':
            keys += 1
            game.showKeys()

        if myarr [row+1][col] == 'D':
            if keys == 1:
                myarr[row][col] = '0'
                row+=1
                myarr[row][col] = '1'
        elif myarr [row+1][col] == 'F':
            return game.win()
        else:
            myarr[row][col] = '0'
            row+=1
            myarr[row][col] = '1'
    turtle.clear()
    drawMap()

def left():
    'For moving left.'
    global myarr
    global row
    global col
    global coins
    global keys
    if (myarr[row][col-1] == '0' or myarr[row][col-1] == 'C' or myarr[row][col-1] == 'K' or myarr [row][col-1] == 'D' or myarr [row][col-1] == 'F'):
        if myarr [row][col-1] == 'C':
            coins += 1
            game.showGold()
        elif myarr [row][col-1] == 'K':
            keys += 1
            game.showKeys()

        if myarr [row][col-1] == 'D':
            if keys == 1:
                myarr[row][col] = '0'
                col-=1
                myarr[row][col] = '1'
                drawMap()
        elif myarr [row][col-1] == 'F':
            return game.win()
        else:
            myarr[row][col] = '0'
            col -= 1
            myarr[row][col] = '1'
    turtle.clear()
    drawMap()

def right():
    'For moving right.'
    global myarr
    global row
    global col
    global coins
    global keys
    if (myarr[row][col+1] == '0' or myarr[row][col+1] == 'C' or myarr[row][col+1] == 'K' or myarr [row][col+1] == 'D' or myarr [row][col+1] == 'F'):
        if myarr [row][col+1] == 'C':
            coins += 1
            game.showGold()  
        elif myarr [row][col+1] == 'K':
            keys += 1
            game.showKeys() 

        if myarr [row][col+1] == 'D':
            if keys == 1:
                myarr[row][col] = '0'
                col+=1
                myarr[row][col] = '1'
                drawMap()
        elif myarr [row][col+1] == 'F':
            return game.win()
        else:
            myarr[row][col] = '0'
            col+=1
            myarr[row][col] = '1'
    turtle.clear()
    drawMap()


'''Oh crap! A time limit!?!?!''' #modified from:  https://stackoverflow.com/questions/63263036/displaying-timer-on-turtle-game (I'm so sorry, nothing I was trying was working and so i had to turn to this DX)

def countdown(time):
    global gameOn
    if time > 0: 
        gameOn = True
        t.clear()
        t.teleport(-30,-300)
        t.write(time, font='courier')
        wn.ontimer(lambda:countdown(time-1),1000)
    elif time == 0:
        gameOn = False
        wn.clearscreen()
        t.teleport(-140,0)
        t.color('red')
        t.write("Time's up", font=('courier', 40, 'normal'))
    else:
        gameOn = False
        t.write('Click Screen',align='center', font='courier')
        wn.onclick(t.clear())
        wn.onclick(lambda x, y: countdown(120))

    
#I WANT TO MAKE IT SO THAT ONLY AFTER YOU CLICK CAN YOU MOVE THE PLAYER!! BOOLEANS?        


'''Oh so you actually want to use the keys to play? ugh...fiiiineee'''
turtle.onkey(up, 'w')
turtle.onkey(left, 'a')
turtle.onkey(down, 's')
turtle.onkey(right, 'd')
turtle.listen()

    
game = Info()
game.showGold()
game.showKeys()
game.showRules()

t=turtle.Turtle()
t.hideturtle()
t.teleport(-150,-300)
t.color('white')
t.write("Click Screen to test your speed", font='courier')


wn.onclick(lambda x, y: countdown(120))


turtle.mainloop()



