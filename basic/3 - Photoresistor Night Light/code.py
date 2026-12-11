
from adafruit_circuitplayground import cp
import time


light_threshold = 40

cp.pixels.brightness = 0.3

while True:


    light_level = cp.light

    print("Light level:", light_level)

    if light_level < light_threshold:


        cp.pixels.fill((255, 200, 50))

    else:


        cp.pixels.fill((0, 0, 0))

    time.sleep(0.1)
