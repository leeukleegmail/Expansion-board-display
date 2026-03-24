import time
from machine import I2C, Pin
from lib.ssd1306 import SSD1306_I2C

I2C_BUS = 0
I2C_SCL = 6
I2C_SDA = 5
I2C_FREQ = 100000
OLED_ADDR = 0x3C
OLED_WIDTH = 128
OLED_HEIGHT = 64
FRAME_DELAY_S = 0.04
BPM = 53
WAVE_BASELINE_Y = 46

HEART_SMALL = (
    "0000110011000",
    "0001111111100",
    "0011111111110",
    "0111111111111",
    "0111111111111",
    "0011111111110",
    "0001111111100",
    "0000111111000",
    "0000011110000",
    "0000001100000",
    "0000000100000",
)

HEART_LARGE = (
    "0001100001100",
    "0011110011110",
    "0111111111111",
    "1111111111111",
    "1111111111111",
    "0111111111111",
    "0011111111110",
    "0001111111100",
    "0000111111000",
    "0000011110000",
    "0000001100000",
)

# Synthetic ECG waveform offsets, one full heartbeat cycle.
ECG_TEMPLATE = (0, 0, 1, 0, 0, -1, -2, -1, 0, 1, 0, -3, 8, -18, 10, -4, 0, 1, 2, 1, 0, 0, 0, -1, 0, 0)


def init_display():
    i2c = I2C(I2C_BUS, scl=Pin(I2C_SCL), sda=Pin(I2C_SDA), freq=I2C_FREQ)
    display = SSD1306_I2C(OLED_WIDTH, OLED_HEIGHT, i2c, addr=OLED_ADDR)
    print("OLED initialized at", hex(OLED_ADDR))
    return display


def show_boot_screen(display):
    display.fill(0)
    display.text("Heart Monitor", 10, 10)
    display.text("Starting...", 22, 28)
    display.show()
    time.sleep(1)


def draw_bitmap(display, x, y, bitmap):
    for row, bits in enumerate(bitmap):
        for col, bit in enumerate(bits):
            if bit == "1":
                display.pixel(x + col, y + row, 1)


def run_heart_monitor(display):
    points = [WAVE_BASELINE_Y] * OLED_WIDTH
    frame = 0

    while True:
        phase = frame % len(ECG_TEMPLATE)
        sample = WAVE_BASELINE_Y + ECG_TEMPLATE[phase]
        if sample < 16:
            sample = 16
        elif sample > OLED_HEIGHT - 1:
            sample = OLED_HEIGHT - 1

        points.pop(0)
        points.append(sample)

        display.fill(0)

        display.text("HR", 0, 0)
        display.text(str(BPM), 20, 0)
        display.text("BPM", 52, 0)

        heart_bitmap = HEART_LARGE if phase in (12, 13, 14) else HEART_SMALL
        draw_bitmap(display, 98, 0, heart_bitmap)

        for x in range(0, OLED_WIDTH, 4):
            display.pixel(x, WAVE_BASELINE_Y, 1)

        for x in range(1, OLED_WIDTH):
            display.line(x - 1, points[x - 1], x, points[x], 1)

        display.show()
        frame += 1
        time.sleep(FRAME_DELAY_S)


def main():
    display = init_display()
    show_boot_screen(display)
    run_heart_monitor(display)


main()
