import turtle
from os import times
from random import randint
import time

ekran = turtle.Screen()
ekran.bgcolor("light blue")
ekran.title("Python Catch The Turtle")
turtle1= turtle.Turtle()
turtle1.color("black")
turtle1.shape("circle")
turtle1.shapesize(3,5)
writer=turtle.Turtle()
writer.color("black")
writer.hideturtle()
writer.penup()
writer.goto(0,350)
zaman=turtle.Turtle()
zaman.color("black")
zaman.penup()
zaman.hideturtle()
zaman.goto(0,300)

skor=0
x=0
timeleft=20
while x==0:
    def timerew():
        global timeleft
        zaman.clear()
        zaman.write(f"Zaman:{timeleft}", align="center", font=("Arial", 24, "bold"))

    timerew()



    def skorr():
        global skor
        writer.clear()
        writer.write(f"Skor:{skor}", align="center", font=("Arial", 24, "bold"))


    skorr()


    koord1 = randint(-360, 360)
    koord2 = randint(-360, 360)
    turtle1.penup()
    time.sleep(0.45)
    turtle1.speed(100)




    def tiklama(x, y):
        global skor
        print("Butona tiklandi")
        skor += 1
        skorr()



    turtle1.goto(koord1, koord2)


    timeleft-=1

    if timeleft == -1:
        turtle1.hideturtle()
        x=1
        zaman.clear()
        zaman.write("Oyun bitti!",align="center",font=("Arial",24,"bold"))
    turtle1.onclick(tiklama)
def tiklama(x, y):
    global skor
    print("Butona tiklandi")
    skor += 1
    skorr()

ekran.mainloop()


    



