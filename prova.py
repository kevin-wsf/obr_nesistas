#!/usr/bin/env pybricks-micropython

from pybricks.hubs import EV3Brick
from pybricks.ev3devices import Motor, ColorSensor, InfraredSensor, UltrasonicSensor
from pybricks.parameters import Port, Direction, Color
from pybricks.tools import wait
from pybricks.robotics import DriveBase

me = Motor(Port.B)
md = Motor(Port.C)

ev3 = EV3Brick()

se = ColorSensor(Port.S1)
sd = ColorSensor(Port.S4)
d = UltrasonicSensor(Port.S3)

velocidade = 100
t = 13
f = 1600
while True:
    if se.color() == Color.GREEN:
        wait(100)
        if sd.color() == Color.GREEN:
            me.stop()
            md.stop()
            wait(500)
            me.run(velocidade)
            md.run(-velocidade)
            wait(2 * f)
        else:
            me.run(velocidade)
            md.run(velocidade)
            wait(1000)
            me.run(-velocidade)
            md.run(velocidade)
            wait(f)
            me.run(velocidade)
            md.run(velocidade)
            wait(200)
    elif sd.color() == Color.GREEN:
        wait(100)
        if se.color() == Color.GREEN:
            me.stop()
            md.stop()
            wait(500)
            me.run(velocidade)
            md.run(-velocidade)
            wait(2 * f)
        else:
            me.run(velocidade)
            md.run(velocidade)
            wait(1000)
            me.run(velocidade)
            md.run(-velocidade)
            wait(f)
            me.run(velocidade)
            md.run(velocidade)
            wait(200)
    elif d.distance() <= 80:
        if se.color() == Color.WHITE and sd.color() == Color.WHITE:
            me.run(150)
            md.run(150)
            wait(1000)
            me.run(-150)
            md.run(-150)
            wait(1000)
            me.run(150)
            md.run(150)
            wait(500)
            me.stop()
            md.stop()
            ev3.screen.print("O preço orifginal era")
            ev3.screen.print("R$120,00")
        else:
            me.stop()
            md.stop()
            wait(1000)
            md.run(100)
            me.run(-100)
            wait(1600)
            me.stop()
            md.stop()
            wait(500)
            me.run(110)
            md.run(62)
            wait(500)
            while True:
                if se.color() == Color.BLACK or sd.color() == Color.BLACK:
                    me.stop()
                    md.stop()
                    wait(500)
                    break
            me.stop()
            md.stop()
            wait(500)
            me.run(100)
            md.run(100)
            wait(750)
            me.run(-100)
            md.run(100)
            wait(1600)
            me.run(velocidade)
            md.run(velocidade)
            wait(500)
    elif sd.color() == Color.RED or se.color() == Color.RED:
        me.run(velocidade)
        md.run(velocidade)
        wait(1000)
        me.run(1000)
        md.run(-1000)
        ev3.speaker.say("i win,i win,i win,i win,i win,i win,i win,i win,i win,i win")
        break
    elif se.color() == Color.BLACK and sd.color() == Color.BLACK:
        me.run(velocidade)
        md.run(velocidade)
        wait(500)
    else:
        re = se.reflection()
        rd = sd.reflection()
        if 35 <= rd:
            rd = 35
        if 35 <= re:
            re = 35

        erro = re - rd

        me.run(velocidade + erro * t)
        md.run(velocidade - erro * t)