import time
from machine import I2C, Pin, RTC
from lib.ssd1306 import SSD1306_I2C
from button_utils import button_press_event, init_buttons
from constants import *
from time_utils import amsterdam_time_now


def log(*args):
    if VERBOSE_LOGGING:
        print(*args)


def init_display():
    i2c = I2C(I2C_BUS, scl=Pin(I2C_SCL), sda=Pin(I2C_SDA), freq=I2C_FREQ)
    display = SSD1306_I2C(OLED_WIDTH, OLED_HEIGHT, i2c, addr=OLED_ADDR)
    log("OLED initialized at", hex(OLED_ADDR))
    return display


def set_rtc_from_constants():
    if not SET_RTC_AT_STARTUP:
        return

    year, month, day, hour, minute, second = RTC_START_DATETIME
    # MicroPython localtime weekday is Monday=0..Sunday=6.
    weekday = time.localtime(time.mktime((year, month, day, hour, minute, second, 0, 0)))[6]
    RTC().datetime((year, month, day, weekday, hour, minute, second, 0))
    log("RTC set from constants:", RTC_START_DATETIME)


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


def show_current_time(display, duration_s=TIME_SCREEN_DURATION_S):
    end_time = time.ticks_add(time.ticks_ms(), int(duration_s * 1000))

    while time.ticks_diff(end_time, time.ticks_ms()) > 0:
        now = amsterdam_time_now(
            TIME_SOURCE_MODE,
            TIME_SOURCE_UTC_OFFSET_HOURS,
            AMSTERDAM_STD_OFFSET_HOURS,
            DISPLAY_TIME_CORRECTION_MINUTES,
        )
        hh_mm_ss = "{:02d}:{:02d}:{:02d}".format(now[3], now[4], now[5])

        display.fill(0)
        display.text("Amsterdam time", 2, 14)
        display.text(hh_mm_ss, 20, 34)
        display.show()
        time.sleep(0.2)


def run_heart_monitor(display, buttons):
    points = [WAVE_BASELINE_Y] * OLED_WIDTH
    frame = 0
    next_allowed_press_ms = 0

    while True:
        now_ms = time.ticks_ms()
        if button_press_event(buttons, log=log) and time.ticks_diff(now_ms, next_allowed_press_ms) >= 0:
            show_current_time(display)
            next_allowed_press_ms = time.ticks_add(time.ticks_ms(), BUTTON_DEBOUNCE_MS)

        phase = frame % len(ECG_TEMPLATE)
        sample = WAVE_BASELINE_Y + ECG_TEMPLATE[phase]
        sample = min(max(sample, 16), OLED_HEIGHT - 1)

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
    set_rtc_from_constants()
    display = init_display()
    buttons = init_buttons(BUTTON_PINS, log=log)
    show_boot_screen(display)
    run_heart_monitor(display, buttons)


if __name__ == "__main__":
    main()
