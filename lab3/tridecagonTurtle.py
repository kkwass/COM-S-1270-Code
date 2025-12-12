# Karlee Wasson   9-25-25
# COM S 1270 1
# 


from turtle import Turtle

def tridecagonTurtle(s, x, y, t):
    t = Turtle()

def main():
    t = Turtle()
    s = int(input("Please Enter the side length: "))
    x = int(input("Please Enter an x coordinate: "))
    y = int(input("Please Enter a y coordinate: ")) 
    t.speed(3)
    t.goto(x, y)
    t.clear()
    t.pensize(8)
    t.begin_fill()
    t.pencolor('blue')
    t.fillcolor('light blue')
    sides = 13
    angle = 360 / sides
    for i in range(sides):
        print('run')
        t.forward(s)
        t.right(angle)
    t.screen.exitonclick()

if __name__ == "__main__":
    main()
