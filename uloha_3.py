import tkinter, random

#Pocet riadkov
M = random.randint(3, 5)
#Pocet stlpcov
N = random.randint(3, 7)

height = N*50
width = M*50
canvas = tkinter.Canvas(height = height, width = width)
canvas.pack()

def plocha():
    x, y = 5, 5
    r = 50
    for i in range(M):
        for z in range(N):
            canvas.create_rectangle(x, y, x+r, y+r)
            y += 50
        x += 50
        y = 1
        
plocha()
