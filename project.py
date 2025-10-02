import turtle

squ_wn = turtle.Screen()
squ_wn.bgcolor("grey")
squ_wn.setup(500, 500)
sq_pen = turtle.Turtle()

sides = 4
angle = 360 / 4

sq_pen.fd(200)
sq_pen.left(angle)

sq_pen.fd(200)
sq_pen.left(angle)

sq_pen.fd(200)
sq_pen.left(angle)

sq_pen.fd(200)
sq_pen.left(angle)

turtle.done()