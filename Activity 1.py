import turtle #importing library
turtle.Screen().bgcolor("Magenta")
turtle.Screen().setup(300,400)
board = turtle.Turtle() #defined variable
num_sides = 4 #variable
side_length = 100
angle = 90
for i in range(num_sides):
    board.forward(side_length)
    board.right(angle)
turtle.done()