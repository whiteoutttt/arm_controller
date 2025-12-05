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
import init as robot
import time


# This program requires LEGO EV3 MicroPython v2.0 or higher.


ev3 = EV3Brick()

if __name__ == "__main__":
    robot.main() # This function sets all the moters to their limits and zeros them at the limits & opens the claw
    

    # Main loop
    while True: # Restarts the loop so we dont have to re-program the box every rerun
 # if the button isnt being pressed, do nothing.
        


        robot.base_Motor.run_target(1000, 0) # put the base in a known position
        time.sleep(2)
        # Open the claw and bring the arm down
        robot.gripper_Motor.run_target(200, -90)  # Negative 90 translates to all the way open
        
        robot.elbow_Motor.run_target(200, -320) # Negative values are down, positive values are up. ~-320 is all the way down
         # Play a sound so we dont go insane


        robot.gripper_Motor.run_until_stalled(200, then=Stop.HOLD, duty_limit=50) # Grip da brick
        robot.elbow_Motor.run_target(200, 0) # Bring the arm all the way up (0, as provided by the init function)
        robot.base_Motor.run_target(200, 600) # Turn around ~180*
        robot.elbow_Motor.run_target(200, -320) # Bring the claw back down
        robot.gripper_Motor.run_target(-500, -90) # Release the brick
        robot.elbow_Motor.run_target(200, 0) # Get the claw out of the way

         # Celebrate and restart the loop 