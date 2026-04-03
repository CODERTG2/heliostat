from machine import I2C, Pin
from ina219 import INA219
import time
import sys

i2c = I2C(0, sda=Pin(0), scl=Pin(1), freq=100000)

devices = i2c.scan()

if not devices:
    print("No INA219 found!")
    sys.exit()
else:
    print("Found device at:", [hex(d) for d in devices])

ina = INA219(i2c)

ina.set_calibration_32V_2A()

while True:
    try:
        v = ina.bus_voltage
        c = ina.current
        p = v * c
        
        print("\n--- Solar Panel Stats ---")
        print("Voltage: {:6.2f} V".format(v))
        print("Current: {:6.2f} mA".format(c))
        print("Power:   {:6.2f} mW".format(p))
        time.sleep(2)
    except OSError:
        print("Lost connection to sensor!")
        time.sleep(1)