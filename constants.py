I2C_BUS = 0
I2C_SCL = 6
I2C_SDA = 5
I2C_FREQ = 100000
OLED_ADDR = 0x3C
OLED_WIDTH = 128
OLED_HEIGHT = 64

BUTTON_PINS = (2,)
BUTTON_DEBOUNCE_MS = 180

FRAME_DELAY_S = 0.04
BPM = 53
WAVE_BASELINE_Y = 46
TIME_SCREEN_DURATION_S = 2

AMSTERDAM_STD_OFFSET_HOURS = 1
# Set to one of: "amsterdam", "utc", "fixed_offset".
# - amsterdam: RTC already in Amsterdam local time.
# - utc: RTC is UTC and will be converted to Amsterdam with DST.
# - fixed_offset: RTC is local time at a fixed UTC offset configured below.
TIME_SOURCE_MODE = "amsterdam"
# Used only when TIME_SOURCE_MODE == "fixed_offset" (e.g. 1 for UTC+1, 2 for UTC+2).
TIME_SOURCE_UTC_OFFSET_HOURS = 1
# Final display correction for fine tuning.
DISPLAY_TIME_CORRECTION_MINUTES = 0

# Optional: set board RTC at startup (useful when RTC is unset/wrong).
# Set True, update RTC_START_DATETIME to current Amsterdam date/time, boot once, then set back to False.
SET_RTC_AT_STARTUP = False
# (year, month, day, hour, minute, second)
RTC_START_DATETIME = (2026, 3, 24, 23, 49, 0)

# Set to True for serial debug logs while tuning hardware.
VERBOSE_LOGGING = False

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
