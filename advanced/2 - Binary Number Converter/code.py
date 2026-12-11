
from adafruit_circuitplayground import cp
import time

# Store the entered binary digits
bits = []

# Previous button states
previous_a = False
previous_b = False

cp.pixels.brightness = 0.3

# Add a binary digit
def add_bit(bit):

    # Clear the old display when starting a new number
    if len(bits) == 0:
        cp.pixels.fill((0, 0, 0))

    # Save the new digit
    bits.append(bit)

    # Find the correct NeoPixel
    pixel = len(bits) - 1

    # Display the digit
    if bit == 1:

        cp.pixels[pixel] = (0, 255, 0)

    else:

        cp.pixels[pixel] = (255, 0, 0)

    print("Digit", len(bits), ":", bit)

    # Check if all ten digits have been entered
    if len(bits) == 10:

        decimal_number = 0

        # Convert binary to decimal
        for digit in bits:

            decimal_number = decimal_number * 2 + digit

        print("Binary number:", "".join(str(digit) for digit in bits))
        print("Decimal equivalent:", decimal_number)

        # Prepare for another number
        bits.clear()

        print("Enter another ten-bit number.")

while True:

    button_a = cp.button_a
    button_b = cp.button_b

    # Button A enters zero
    if button_a and not previous_a and not button_b:

        add_bit(0)

    # Button B enters one
    elif button_b and not previous_b and not button_a:

        add_bit(1)

    # Update button states
    previous_a = button_a
    previous_b = button_b

    time.sleep(0.01)
