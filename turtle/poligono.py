import turtle

t = turtle.Turtle()

lados = 5
angulo = 360 / lados

for i in range(lados):
    t.forward(100)
    t.right(angulo)

turtle.done()
