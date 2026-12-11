
from adafruit_circuitplayground import cp
import time


previous_direction = ""

cp.pixels.brightness = 0.3

while True:


    x, y, z = cp.acceleration


    direction = []

    if x > 1:
        direction.append("RIGHT")

    elif x < -1:
        direction.append("LEFT")

    if y > 1:
        direction.append("FORWARD")

    elif y < -1:
        direction.append("BACKWARD")


    if len(direction) == 0:

        current_direction = "LEVEL"

        cp.pixels.fill((0, 255, 0))

        frequency = 440

    else:

        current_direction = " ".join(direction)

        cp.pixels.fill((0, 0, 0))

        # Right
        if x > 1:
            cp.pixels[0] = (255, 0, 0)

        # Left
        elif x < -1:
            cp.pixels[5] = (255, 0, 0)

        # Forward
        if y > 1:
            cp.pixels[2] = (0, 0, 255)

        # Backward
        elif y < -1:
            cp.pixels[7] = (0, 0, 255)

        frequency = 600


    if current_direction != previous_direction:

        print("Board position:", current_direction)

        cp.play_tone(frequency, 0.1)

        previous_direction = current_direction

    time.sleep(0.05)
