import turtle

t = turtle.Turtle()

def ir_para(x, y):
    t.goto(x, y)

turtle.Screen().onscreenclick(ir_para)

turtle.done()
