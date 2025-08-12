import turtle
turtle.Screen().bgcolor("cyan")
turtle.Screen().setup(300,400)
square = turtle.Turtle()
num_sides = 4
angle = 360 / num_sides
side_length = 100
for i in range(num_sides ):
    square.forward(side_length)
    square.right(angle)