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
- Fixed I2C config in `main.py`: `I2C_BUS = 0`, `I2C_SCL = 6`, `I2C_SDA = 5`, `I2C_FREQ = 100000`, `OLED_ADDR = 0x3C`
- Tuning options in `main.py`: `BPM`, `FRAME_DELAY_S`, `WAVE_BASELINE_Y`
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

