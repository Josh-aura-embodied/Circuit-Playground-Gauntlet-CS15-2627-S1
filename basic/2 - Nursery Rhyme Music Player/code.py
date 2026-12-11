
from adafruit_circuitplayground import cp
import time


song = [
    (659, 0.3),
    (587, 0.3),
    (523, 0.3),
    (587, 0.3),
    (659, 0.3),
    (659, 0.3),
    (659, 0.5),

    (587, 0.3),
    (587, 0.3),
    (587, 0.5),

    (659, 0.3),
    (784, 0.3),
    (784, 0.5),

    (659, 0.3),
    (587, 0.3),
    (523, 0.3),
    (587, 0.3),
    (659, 0.3),
    (659, 0.3),
    (659, 0.3),
    (659, 0.3),

    (587, 0.3),
    (587, 0.3),
    (659, 0.3),
    (587, 0.3),
    (523, 0.5)
]

def play_song():

    for frequency, duration in song:

        cp.play_tone(frequency, duration)
        time.sleep(0.05)

while True:

    if cp.button_a or cp.button_b:

        play_song()

        while cp.button_a or cp.button_b:
            time.sleep(0.01)

    time.sleep(0.01)
