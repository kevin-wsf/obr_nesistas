#!/usr/bin/env pybricks-micropython

# ==== IMPORTS ====
from pybricks.hubs import EV3Brick
from pybricks.ev3devices import Motor, ColorSensor, InfraredSensor, UltrasonicSensor
from pybricks.parameters import Port, Direction, Color
from pybricks.tools import wait
from pybricks.robotics import DriveBase

ev3 = EV3Brick()

roda_esquerda = Motor(Port.B)
roda_direita = Motor(Port.C)

garra_esquerda = Motor(Port.A)
garra_direita = Motor(Port.D)

cor_esquerda = ColorSensor(Port.S1)
cor_direita = ColorSensor(Port.S4)
sensor_distancia = UltrasonicSensor(Port.S3)

roda_direita.run(100)
roda_esquerda.run(100)
wait(2000)

roda_direita.run(-100)
roda_esquerda.run(-100)
wait(2000)

roda_direita.run(100)
roda_esquerda.run(100)
wait(1000)

roda_direita.run(-100)
roda_esquerda.run(100)
wait(3000)

roda_direita.run(100)
roda_esquerda.run(-100)
wait(3000)

roda_direita.stop()
roda_esquerda.stop()

## Garra Avança
garra_direita.run(30)
garra_esquerda.run(-30)
wait(2000)

## Garra retrai
garra_direita.run(-30)
garra_esquerda.run(30)
wait(2000)

for i in range(3):
    ev3.speaker.say("Hello, my names is Rick, I love Jackson and i have a report")