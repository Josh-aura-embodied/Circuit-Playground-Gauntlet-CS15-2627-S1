
from adafruit_circuitplayground import cp
import random
import time

cp.pixels.brightness = 0.3

while True:

    # Wait until both buttons are released
    while cp.button_a or cp.button_b:
        time.sleep(0.01)

    # Get ready signal
    cp.pixels.fill((0, 0, 255))
    print("Get ready")

    # Random waiting period
    wait_time = random.uniform(2, 5)
    elapsed = 0

    false_start = False
    false_a = False
    false_b = False

    # Check for early button presses
    while elapsed < wait_time:

        false_a = cp.button_a
        false_b = cp.button_b

        if false_a or false_b:
            false_start = True
            break

        time.sleep(0.01)
        elapsed += 0.01

    # Handle an early button press
    if false_start:

        cp.pixels.fill((255, 0, 0))

        if false_a and false_b:

            print("Both players started early")
            print("Round is a draw.")

        elif false_a:

            print("Player 1 started too early")
            print("Player 2 wins")

        else:

            print("Player 2 started too early")
            print("Player 1 wins")

    else:

        # Turn all NeoPixels white
        cp.pixels.fill((255, 255, 255))

        print("GO")

        # Wait for the first player to press
        while not cp.button_a and not cp.button_b:
            time.sleep(0.001)

        a_pressed = cp.button_a
        b_pressed = cp.button_b

        if a_pressed and b_pressed:

            print("Both players pressed")
            print("Round is a draw.")

            cp.pixels.fill((255, 150, 0))

        elif a_pressed:

            print("Player 1 wins")

            cp.pixels.fill((0, 255, 0))

        else:

            print("Player 2 wins")

            cp.pixels.fill((0, 255, 0))

    # Show the result
    time.sleep(2)

    # Turn off the NeoPixels
    cp.pixels.fill((0, 0, 0))

    print("New round starting")

    time.sleep(1)
