
from adafruit_circuitplayground import cp
import time


def convert_value(value):

    result = int((value + 9.8) * 255 / 19.6)


    if result < 0:
        result = 0

    if result > 255:
        result = 255

    return result

cp.pixels.brightness = 0.3

while True:


    x, y, z = cp.acceleration


    red = convert_value(x)
    green = convert_value(y)
    blue = convert_value(z)


    cp.pixels.fill((red, green, blue))

    print("Red:", red)
    print("Green:", green)
    print("Blue:", blue)

    time.sleep(0.05)
