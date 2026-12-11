
from adafruit_circuitplayground import cp
import time

# Starting rainbow position
offset = 0

# Create a rainbow colour
def wheel(position):

    position = position % 256

    if position < 85:

        return (
            255 - position * 3,
            position * 3,
            0
        )

    elif position < 170:

        position -= 85

        return (
            0,
            255 - position * 3,
            position * 3
        )

    else:

        position -= 170

        return (
            position * 3,
            0,
            255 - position * 3
        )

cp.pixels.brightness = 0.3

while True:


    if cp.switch:
        direction = 1

    else:
        direction = -1


    for pixel in range(10):

        color_position = (pixel * 25 + offset) % 256

        cp.pixels[pixel] = wheel(color_position)


    offset = (offset + direction * 3) % 256

    time.sleep(0.05)
