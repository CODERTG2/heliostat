from machine import Pin, PWM
from time import sleep

servo = PWM(Pin(15))
servo.freq(50)

def set_angle(angle):
    duty = int((angle / 180) * (8191 - 1638) + 1638)
    servo.duty_u16(duty)

while True:
	set_angle(0)
	sleep(1)
	set_angle(180)
	sleep(1)