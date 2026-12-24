import turtle as t
import random 

tim = t.Turtle()
t.colormode(255)

def color():
    r = random.randint(0,255)
    g  = random.randint(0,255)
    b = random.randint(0,255)
    
    return [r,g,b]

tim.pensize(3)
tim.speed("fastest") 
screen = t.Screen()
 
 
def drawsprial(size):
    
    for _ in range(int(360/size)):
        
        tim.color(color())
        tim.setheading(tim.heading() + size)
        tim.circle(100)

    
drawsprial(5)


""" for _ in range(200):
    
    tim.forward(30)
    tim.color(color())
    tim.setheading(random.choice(directions)) """ 
    
