from turtle import *
import colorsys

bgcolor('black')
tracer(2)  # Corregido el nombre de la función y cambiado el argumento
pensize(2)
h = 0

for i in range(195):
    color = colorsys.hsv_to_rgb(h, 0.9, 1)
    h += 0.006
    pencolor(color)
    left(179)  # Corregido el nombre de la función
    backward(i * 0.1)
    circle(i * 0.3, 120)
    right(14)  # Corregido el nombre de la función
    forward(i * 0.1)
    circle(i * 0.3, 120)

done()
