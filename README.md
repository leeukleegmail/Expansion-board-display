# Expansion Board Heart Display - ESP32-S3 (MicroPython)

Display a heart-rate style waveform and a beating heart icon on the Seeed Studio XIAO ESP32-S3 expansion board OLED using MicroPython.

## Hardware
- **Board**: Seeed Studio XIAO ESP32-S3
- **Expansion Board**: Seeed XIAO expansion board
- **Display**: SSD1306 OLED (128x64, I2C)

## Project Setup

### Prerequisites
- MicroPython firmware for ESP32-S3 (download from [micropython.org](https://micropython.org/download/esp32-s3/))
- `esptool.py` for flashing firmware
- `mpremote` for file upload and serial access

### Installation

#### 1. Install MicroPython Firmware
```bash
# Download latest ESP32-S3 firmware
# Flash to device (replace /dev/cu.usbmodem* with your port)
esptool.py --chip esp32s3 --port /dev/cu.usbmodem* write_flash -z 0 ESP32_GENERIC_S3-LATEST.bin
```

#### 2. Install Required Tools
```bash
pip install esptool mpremote
```

#### 3. Upload SSD1306 Library
```bash
# Create lib folder on device
mpremote mkdir :/lib

# Copy ssd1306.py to device
mpremote cp ssd1306.py :/lib/
```

(Get `ssd1306.py` from [MicroPython repository](https://github.com/micropython/micropython-stubs/blob/master/micropython/stubs/esp32/ssd1306.py))

#### 4. Upload Main Script
```bash
mpremote cp main.py :/main.py
```

### Running

```bash
# Connect and watch output
mpremote mount . -- exec "exec(open('main.py').read())"

# Or just run main.py on device
mpremote reset
```

## Demo Media

Add your captured media files to `docs/media/` and keep these names for automatic rendering in the README:

- `docs/media/heart-monitor.gif`
- `docs/media/heart-monitor.png`

### GIF Preview

![Heart monitor animation](docs/media/heart-monitor.gif)

### Screenshot

![Heart monitor screenshot](docs/media/heart-monitor.png)

## Features
- Animated heart-rate waveform (ECG-style scrolling line)
- Beating heart icon animation (small/large pulse)
- BPM label display (`72 BPM` by default)
- SSD1306 OLED over I2C using MicroPython `machine` module
- Fast development cycle (no compile step)

## Wiring
| XIAO ESP32-S3 | Display (SSD1306) |
|---------------|------------------|
| 5V            | VCC              |
| GND           | GND              |
| D5 (GPIO 6)   | SCL              |
| D4 (GPIO 5)   | SDA              |

## Notes
- Configuration values are centralized in `constants.py` (I2C, button, display timing, and timezone settings)
- Helper modules split logic by concern: `button_utils.py` (button init/edge detection) and `time_utils.py` (Amsterdam timezone conversion)
- Fixed I2C config in `constants.py`: `I2C_BUS = 0`, `I2C_SCL = 6`, `I2C_SDA = 5`, `I2C_FREQ = 100000`, `OLED_ADDR = 0x3C`
- Button input is configured in `constants.py` for expansion-board key on `GPIO2` via `BUTTON_PINS = (2,)`
- Time display is converted to Europe/Amsterdam with automatic EU DST transitions (CET/CEST)
- Time behavior is set in `constants.py` via `TIME_SOURCE_MODE`:
	- `"amsterdam"`: RTC already in Amsterdam local time
	- `"utc"`: RTC is UTC (app converts to Amsterdam + DST)
	- `"fixed_offset"`: RTC is local at `TIME_SOURCE_UTC_OFFSET_HOURS`
- Default is `TIME_SOURCE_MODE = "fixed_offset"` with `TIME_SOURCE_UTC_OFFSET_HOURS = 1`
- Use `DISPLAY_TIME_CORRECTION_MINUTES` for final minute-level correction if needed
- If RTC is wrong, use `SET_RTC_AT_STARTUP = True` and update `RTC_START_DATETIME` in `constants.py`, run once, then set it back to `False`
- Set `VERBOSE_LOGGING = True` in `constants.py` to print hardware/debug logs over serial
- Press detection is edge-from-idle (polarity-agnostic), so it works for both active-low and active-high wiring
- If the button still does not trigger, update `BUTTON_PINS` to include the exact GPIO used by your board button
- Tuning options in `constants.py`: `BPM`, `FRAME_DELAY_S`, `WAVE_BASELINE_Y`
- Monitor speed: 115200 baud
- MicroPython filesystem: ~1 MB available on XIAO ESP32-S3
- Press Ctrl+C to stop execution via `mpremote`

## Troubleshooting

### OSError: [Errno 116] ETIMEDOUT
This usually means the OLED is not acknowledging I2C writes.

- Check power first: OLED VCC to 5V (or 3V3 if your module requires it) and GND to GND.
- Confirm signal wiring: SDA and SCL are not swapped.
- Verify `OLED_ADDR` in `main.py` matches your module (common values are `0x3C` and `0x3D`).
- If needed, lower `I2C_FREQ` to `50000` and test again.

