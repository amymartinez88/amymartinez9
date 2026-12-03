'''
Project 1
CS110 Fall 2026
Amy Martinez
'''

from turtle import * 

# Setup 
speed(4)
pensize(4)
bgcolor("#dd99ff")

# Draw tringle - tringle 
penup()
goto(100, 50)
pendown()
color("#990033")
begin_fill()
for i in range(3):
    forward(100)
    left(120)
end_fill()

# Draw square - square
penup()
goto(-220, -50)
pendown()
squarecolor=("#ff66b3")
color(squarecolor)
begin_fill()
for i in range(4):
    forward(100)
    left(90)
end_fill()

# Draw circle - circle
penup()
goto(-60, 70)
pendown()
color("#ccccff")
begin_fill()
circle(120)
end_fill()

# Draw hexagon - hexagon
penup()
goto(5, -330)
pendown()
color("#b3ffe0")
sides=200
begin_fill()
for i in range(6):
    forward(sides)
    left(60)
end_fill()
done()