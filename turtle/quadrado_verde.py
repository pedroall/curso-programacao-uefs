import turtle

t = turtle.Turtle()

turtle.bgcolor('black')
t.color('green')
t.pensize(5)

for i in range(4):
    t.forward(150)
    t.right(90)

turtle.done()
