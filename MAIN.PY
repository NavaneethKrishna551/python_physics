import turtle as tu

# Assuming you have a custom module named shapes with a function polygon
import shapes as sh

screen = tu.Screen()
screen.screensize(500, 500)
screen.title('Draw_v2') 

bob = tu.Turtle()
bob.shape("circle")
bob.pu()
bob.goto(0,100)
sy = bob.ycor()
x = 0

while sy > -50 and x < 100:
    sy -=1
    x += 1

    bob.goto(x,sy)


    


screen.mainloop()
