import turtle # Import da turtle from graphics libary.

# Make background
screen = turtle.Screen()
screen.bgcolor("black")

# Set up da TURTLE(PEN toole)
pen = turtle.Turtle()       # Create pen named turtle
pen.speed(0)                # Set the turtles speed to 0 for instant draw
pen.pensize(2)              # Set da width of da pen line

# List of colors for pen to cycle
color = [ "crimson","gold","teal"]

# DRAW SPIRAL PATTERN
for i in range(360):
    pen.pencolor(color[i % 3])
    pen.forward(i * 5 / 10)
    pen.left(45)

pen.hideturtle()
screen.mainloop()