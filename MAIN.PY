import turtle as tu
import shapes as sh

ys = []

screen = tu.Screen()
screen.screensize(500, 500)
screen.title('Draw_v2') 

bob = tu.Turtle()
bob.shape("circle")
bob.pu()
bob.goto(0,100)
ty = bob.ycor()
x = 0
if ty not in ys:
    ys.append(ty)
else:
    bob.goto(0,ty+5)

objone = tu.Turtle()
objone.shape("square")
objone.pu()
objone.goto(0,100)
oy = objone.ycor()
ox = 0
if oy not in ys:
    ys.append(oy)
else:
    objone.goto(0,oy+50)


while ty > -50 and x < 100:
    ty -= 1
    x += 1

    bob.goto(x,ty)


screen.mainloop()
