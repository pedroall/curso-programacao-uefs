import turtle

t = turtle.Turtle()

turtle.color('gold')
turtle.begin_fill()
for i in range(5):
    turtle.forward(100)
    turtle.right(145)
turtle.end_fill()

turtle.done()
