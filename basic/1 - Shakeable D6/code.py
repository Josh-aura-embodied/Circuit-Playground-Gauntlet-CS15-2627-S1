
from adafruit_circuitplayground import cp
import random
import time


dice_faces = [
    [4],
    [0, 9],
    [0, 4, 9],
    [0, 2, 7, 9],
    [0, 2, 4, 7, 9],
    [0, 2, 3, 6, 7, 9]
]

cp.pixels.brightness = 0.3

while True:


    if cp.shake(shake_threshold=20):


        result = random.randint(1, 6)


        cp.pixels.fill((0, 0, 0))


        for pixel in dice_faces[result - 1]:
            cp.pixels[pixel] = (255, 255, 255)

        print("You rolled:", result)

        time.sleep(1)

        cp.pixels.fill((0, 0, 0))


        time.sleep(0.5)

    time.sleep(0.01)
