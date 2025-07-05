import tkinter, random

canvas = tkinter.Canvas()
canvas.pack()

def slnko(n, strana, luc):
    x = random.randint(-350, 300)
    y = random.randint(100, 220)
    n = random.randint(5, 15)
    strana = random.randint(10, 20)
    for i in range(n):
        canvas.create_line(x, y, x+strana, y+strana)
        print(x)
        x += strana
        y -= strana
    #def obdlznik(a, b):
        #canvas.create_rectangle(x, y, x+a, y+b)

slnko(5, 15, 50)
