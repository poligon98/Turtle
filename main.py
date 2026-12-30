#Turtle Graphics Game
import turtle
import math
import random
from pygame import mixer
import pygame

# set up screen
wn = turtle.Screen()
wn.bgcolor("lightgreen")
wn.bgpic("Space.png")
wn.tracer(2)

#Initiate mixer
pygame.mixer.init()

# draw border
mypen = turtle.Turtle()
mypen.color("white")
mypen.penup()
mypen.setposition(-350,-300)
mypen.pendown()
mypen.pensize(3)
for side in range(2):
    mypen.forward(700)
    mypen.left(90)
    mypen.forward(600)
    mypen.left(90)
mypen.hideturtle()


# create player turtle
player = turtle.Turtle()
player.color("blue")
player.shape("turtle")
player.penup()
player.speed(0)

#Create the score variable
score = 0

# Create goals
maxGoals = 6
goals = []


for count in range (maxGoals):
    goals.append (turtle.Turtle())
    goals[count].color("red")
    goals[count].shape("circle")
    goals[count].penup()
    goals[count].speed(0)
    goals[count].setposition(random.randint(-100, 100), random.randint(-100, 100))

speed = 0.5

# define functions
def turnleft():
    player.left(30)
def turnright():
    player.right(30)
def increasespeed():
    global speed
    speed += 0.5
def decrasespeed():
    global speed
    speed -= 0.5

def isCollision(turtle1,turtle2):
    # Collision checking
    xDist = turtle1.xcor() - turtle2.xcor()
    yDist = turtle1.ycor() - turtle2.ycor()
    distance = math.sqrt(math.pow(xDist, 2) + math.pow(yDist, 2))

    if distance < 20:
        return True
    else:
        return False

def boundarycheck(turtle):
    if turtle.xcor() > 350 or turtle.xcor() < -350:
        turtle.right(180)
        bounce_sound = mixer.Sound ('bell toll2.wav')
        bounce_sound.play()
    if turtle.ycor() > 300 or turtle.ycor() < -300:
        turtle.right(180)
        bounce_sound = mixer.Sound('bell toll2.wav')
        bounce_sound.play()

#set keyboard input
turtle.listen()
turtle.onkey(turnleft, "Left")
turtle.onkey(turnright, "Right")
turtle.onkey(increasespeed, "Up")
turtle.onkey(decrasespeed, "Down" )


#Game loop
while True:
    player.forward(speed)

    #Boundary Checking
    boundarycheck(player)


    #Move the Goal
    for count in range(maxGoals):
        goals[count].forward(0.4)
        boundarycheck(goals[count])

        # Collision Checking
        if isCollision(player, goals[count]):
            goals[count].setposition(random.randint(-350, 350), random.randint(-300, 300))
            goals[count].right(random.randint(0, 360))
            collect_sound = mixer.Sound('pop.wav')
            collect_sound.play()
            score += 1
            #Draw the score on the screen
            mypen.undo ()
            mypen.penup()
            mypen.hideturtle()
            mypen.setposition (-300,-250)
            scorestring = "Score: %s" %score
            mypen.write(scorestring, False, align="left", font=("Playfair", 14,"normal"))



turtle.done()