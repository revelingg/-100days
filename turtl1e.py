from turtle import Turtle, Screen


t = Turtle()

def draw_shape(num_sides):
    angle = 360 / num_sides
    for i in range(num_sides):
        t.forward(100)
        t.right(angle)
        t.color()
        
        
for s in range(3,11):
    draw_shape(s)
   