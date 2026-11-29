import turtle

from datetime import datetime





t = turtle.Turtle()
s = turtle.Screen()
u = turtle.Turtle()
z = turtle.Turtle()
sekunden_zeiger = turtle.Turtle()
minuten_zeiger = turtle.Turtle()
stunden_zeiger = turtle.Turtle()

t.hideturtle()
t.penup()
s.tracer(0)
s.bgcolor()
t.speed(0)
z.speed(0)
sekunde=0
u.hideturtle()
z.hideturtle()
sekunden_zeiger.hideturtle()
minuten_zeiger.hideturtle()
stunden_zeiger.hideturtle()
sekunden_zeiger.color("red")
sekunden_zeiger.pensize(2)
minuten_zeiger.pensize(4)
stunden_zeiger.pensize(8)
z.pensize(10)
z.dot(14)





z.penup()
z.goto(0, -260)
z.pendown()
z.circle(260)
 
for zahl in range(1, 13):
   z.teleport(0,0)
   z.penup()
   z.sety(z.ycor() - 20)
   
   z.setheading(90-(zahl*30))
   z.fd(220)
   z.write(zahl,
              align="center",
              font=("Arial", 30, "bold"))
   z.teleport(0,0)
  



def aktualisieren():
    jetzt = datetime.now()

    stunde = jetzt.hour
    minute = jetzt.minute
    sekunde = jetzt.second
    t.goto(0, 300)
    
    t.clear()

    t.write(f"{stunde:02d}:{minute:02d}:{sekunde:02d}",
             align="center",
               font=("Arial", 24, "bold"))
    
    s.update()

    s.ontimer(aktualisieren, 1000)
aktualisieren()

try:
    while True:
         jetzt = datetime.now()

         stunde = jetzt.hour
         minute = jetzt.minute
         sekunde = jetzt.second
         sekunden_zeiger.teleport(0,0)
         sekunden_zeiger.clear()
         sekunden_zeiger.setheading(90 - (sekunde * 6))
         sekunden_zeiger.fd(200)
         minuten_zeiger.teleport(0,0)
         minuten_zeiger.clear()
         minuten_zeiger.setheading(90 - (minute * 6))
         minuten_zeiger.fd(180)
         stunden_zeiger.teleport(0,0)
         stunden_zeiger.clear()
         stunden_zeiger.setheading(90 - ((stunde % 12) * 30 + minute * 0.5))
         stunden_zeiger.fd(110)
         s.update()
except turtle.Terminator:
     pass



s.exitonclick()
