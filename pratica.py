#!/usr/bin/env pybricks-micropython

from pybricks.hubs import EV3Brick
from pybricks.ev3devices import Motor, ColorSensor, InfraredSensor, UltrasonicSensor
from pybricks.parameters import Port, Direction, Color
from pybricks.tools import wait
from pybricks.robotics import DriveBase

ev3 = EV3Brick()

me = Motor(Port.B)
md = Motor(Port.C)

se = ColorSensor(Port.S1)
sd = ColorSensor(Port.S4)
d = UltrasonicSensor(Port.S3)

velocidade = 150
t = 6
f = 1600

while True:
    re = se.reflection()
    rd = sd.reflection()

    ce = se.color()
    cd = sd.color()

    print(re, rd)
    print(ce, cd)
    print("")
    if 35 <= rd:
        rd = 35
    if 35 <= re:
        re = 35

    erro = re - rd

    me.run(velocidade + erro * t)
    md.run(velocidade - erro * t)

    if ce == Color.RED() or cd == Color.RED():
        me.stop()
        md.stop()
        ev3.speaker.say("Fuck everyonec Fuck everyone, Fuck everyone, Fuck everyone, Fuck everyone")