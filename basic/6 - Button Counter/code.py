
from adafruit_circuitplayground import cp
import time


counter = 0


previous_a = False
previous_b = False


def display_digit(number, start_pixel, color):

    for bit in range(4):

        if number & (8 >> bit):
            cp.pixels[start_pixel + bit] = color

        else:
            cp.pixels[start_pixel + bit] = (0, 0, 0)


def display_counter():

    tens = counter // 10
    ones = counter % 10


    display_digit(tens, 0, (0, 0, 255))


    display_digit(ones, 4, (0, 255, 0))

    cp.pixels[8] = (0, 0, 0)
    cp.pixels[9] = (0, 0, 0)

    print("Counter:", counter)

cp.pixels.brightness = 0.3

display_counter()

while True:

    button_a = cp.button_a
    button_b = cp.button_b


    if button_a and not previous_a and counter < 99:

        counter += 1
        display_counter()


    if button_b and not previous_b and counter > 0:

        counter -= 1
        display_counter()

    previous_a = button_a
    previous_b = button_b

    time.sleep(0.01)
