import turtle

t = turtle.Turtle()

cores = ['red', 'blue', 'green', 'yellow']

for cor in cores:
    t.color(cor)
    t.forward(150)
    t.right(90)

turtle.done()
