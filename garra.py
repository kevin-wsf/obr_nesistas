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

while True:
    for i in range(5):
        ev3.speaker.say("Olá Rick, como é ter um laudo?")
        wait(500)
    for i in range(3):
        ev3.speaker.say("Oiii galera, meu nome é rick e eu gosto do Sonic, thceeee thceeeee")
        wait(500)