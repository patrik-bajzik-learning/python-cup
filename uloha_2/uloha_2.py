import tkinter, random, time

canvas = tkinter.Canvas(width = 500, height = 500)
canvas.pack()

#Macka
zviera0 = tkinter.PhotoImage(file="zviera0.png")
canvas.create_image(50, 55, image=zviera0)
#Hus
zviera1 = tkinter.PhotoImage(file="zviera1.png")
canvas.create_image(110, 100, image=zviera1)
#Kohut
zviera2 = tkinter.PhotoImage(file="zviera2.png")
canvas.create_image(200, 50, image=zviera2)
#Krava
zviera3 = tkinter.PhotoImage(file="zviera3.png")
canvas.create_image(330, 100, image=zviera3)
#Prasa
zviera4= tkinter.PhotoImage(file="zviera4.png")
canvas.create_image(430, 150, image=zviera4)

#Nahodne_stopy
stopy0 = tkinter.PhotoImage(file="stopy0.png")
stopy1 = tkinter.PhotoImage(file="stopy1.png")
stopy2 = tkinter.PhotoImage(file="stopy2.png")
stopy3 = tkinter.PhotoImage(file="stopy3.png")
stopy4 = tkinter.PhotoImage(file="stopy4.png")

stopy = random.choice((stopy0, stopy1, stopy2, stopy3, stopy4))
canvas.create_image(100, 400, image=stopy)

def zvieratko(event):
    if stopy0:
        x, y = event.x, event.y
        if x <= 75 and x >= 25 and y <= 85 and y >= 35:
            a = 100
            b = 365
            while a < 450:
                canvas.create_image(a, b, image=zviera0)
                canvas.create_image(a, 400, image=stopy0)
                a += 90
    if stopy1:
        x, y = event.x, event.y
        if x <= 135 and x >= 90 and y <= 145 and y >= 55:
            a = 100
            b = 365
            while a < 450:
                canvas.create_image(a, b, image=zviera1)
                canvas.create_image(a, 400, image=stopy1)
                a += 90
            
    if stopy2:
        x, y = event.x, event.y
        if x <= 230 and x >= 160 and y <= 75 and y >= 10:
            a = 100
            b = 365
            while a < 450:
                canvas.create_image(a, b, image=zviera2)
                canvas.create_image(a, 400, image=stopy2)
                a += 90
    if stopy3:
        x, y = event.x, event.y
        if x <= 375 and x >= 250 and y <= 170 and y >= 40:
            a = 100
            b = 365
            while a < 450:
                canvas.create_image(a, b, image=zviera3)
                canvas.create_image(a, 400, image=stopy3)
                a += 150
    if stopy4:
        x, y = event.x, event.y
        if x <= 480 and x >= 380 and y <= 175 and y >= 125:
            a = 100
            b = 365
            while a < 450:
                canvas.create_image(a, b, image=zviera4)
                canvas.create_image(a, 400, image=stopy4)
                a += 110

canvas.bind("<Button-1>", zvieratko)
