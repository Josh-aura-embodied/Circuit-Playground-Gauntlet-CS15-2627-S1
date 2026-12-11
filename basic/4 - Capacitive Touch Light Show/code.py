
from adafruit_circuitplayground import cp
import time

# Seven touch pads
touch_pads = [
    "touch_A1",
    "touch_A2",
    "touch_A3",
    "touch_A4",
    "touch_A5",
    "touch_A6",
    "touch_A7"
]

# NeoPixel groups for each touch pad
pixel_groups = [
    [0, 1],
    [2, 3],
    [4],
    [5, 6],
    [7],
    [8],
    [9]
]

# Colours for each group
colors = [
    (255, 0, 0),
    (255, 100, 0),
    (255, 255, 0),
    (0, 255, 0),
    (0, 0, 255),
    (75, 0, 130),
    (255, 0, 255)
]

# Remember which lights are on
light_states = [False] * 7

# Remember previous touch states
previous_touches = [False] * 7

cp.pixels.brightness = 0.3

while True:

    for index in range(7):

        # Read the current touch state
        touched = getattr(cp, touch_pads[index])

        # Detect a new touch
        if touched and not previous_touches[index]:

            # Toggle the light state
            light_states[index] = not light_states[index]

            # Update the associated NeoPixels
            for pixel in pixel_groups[index]:

                if light_states[index]:
                    cp.pixels[pixel] = colors[index]

                else:
                    cp.pixels[pixel] = (0, 0, 0)

        # Save the current touch state
        previous_touches[index] = touched

    time.sleep(0.01)
