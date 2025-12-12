# Karlee Wasson   9-25-25
# COM S 1270 1
# Draws multiple tridecagons in a line.


from turtle import Turtle


def drawtridecagonTurtle(t, s, x, y):
    for _ in range(13):
        t.goto(x, y)
        t.forward(s)
        t.right(360 / 13)

def drawmultipletridecagons(s, x, t, y, nr, sr):
    for i in range(nr):
        new_x = x + i * sr
        drawtridecagonTurtle(s, new_x, t, y)


def main():
    t = Turtle()
    t.penup()
    s = int(input("Please Enter the side length: "))
    x = int(input("Please Enter an x coordinate: "))
    y = int(input("Please Enter a y coordinate: ")) 
    t.speed(3)
    t.clear()
    t.pensize(8)
    t.begin_fill()
    t.pencolor('blue')
    t.fillcolor('light blue')
    nr = int(input("How many tridecagons do you want drawn?: "))
    sr = int(input("Enter an integer: "))
    drawmultipletridecagons(s, t, x, y, nr, sr)

    t.screen.exitonclick()            

if __name__ == "__main__":
    main()
