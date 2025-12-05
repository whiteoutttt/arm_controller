#!/usr/bin/env pybricks-micropython
from pybricks.hubs import EV3Brick
from pybricks.ev3devices import (
    Motor,
    TouchSensor,
    ColorSensor,
    InfraredSensor,
    UltrasonicSensor,
    GyroSensor,
)
from pybricks.parameters import Port, Stop, Direction, Button, Color
from pybricks.tools import wait, StopWatch, DataLog
from pybricks.robotics import DriveBase
from pybricks.media.ev3dev import SoundFile, ImageFile
import sys

# Module-level device variables (initialized in main)
global ev3 = EV3Brick()
gripper_Motor = None
elbow_Motor = None
base_Motor = None
base_switch = None
elbow_sensor = None

global_error = 0


def main():
    global gripper_Motor, elbow_Motor, base_Motor, base_switch, elbow_sensor

    # Bring up the Motors and Sensors (assign to module-level vars so init_* can access)
    gripper_Motor = Motor(Port.A)
    elbow_Motor = Motor(Port.B, Direction.COUNTERCLOCKWISE)
    base_Motor = Motor(Port.C, Direction.COUNTERCLOCKWISE)
    
    base_switch = TouchSensor(Port.S1)
    elbow_sensor = ColorSensor(Port.S3)  # Expects WHITE when arm is fully up

    try:
        init_elbow()
        init_base()
        init_gripper()
    except Exception as e:  # Catch any initialization error
        try:
            ev3.speaker.play_file("button8.wav")
        except Exception:
            pass
        print("Caught an exception: " + str(e))
        sys.exit(1)

    return 0


def init_elbow():
    # Use the module-level elbow_Motor and elbow_sensor
    elbow_Motor.control.limits(speed=60, acceleration=120)
    elbow_Motor.run_time(-30, 1000)
    elbow_Motor.run(35)
    while elbow_sensor.reflection() < 32:  # Read until the sensor is confident
        wait(10)
    elbow_Motor.reset_angle(0)  # Zero out at this point
    elbow_Motor.hold()
    wait(50)


def init_base():
    base_Motor.control.limits(speed=250, acceleration=200)
    base_Motor.run(-60)
    while not base_switch.pressed():  # Wait until the button depresses
        wait(10)
    base_Motor.reset_angle(0)  # Zero out at this angle
    base_Motor.run_target(250, 100)
    wait(50)


def init_gripper():
    gripper_Motor.run_until_stalled(200, then=Stop.COAST, duty_limit=50)  # Stall
    gripper_Motor.reset_angle(0)  # Zero out at this angle
    gripper_Motor.run_target(200, -90)  # Open Gripper (-90 from 0)
    wait(50)


