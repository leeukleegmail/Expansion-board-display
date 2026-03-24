from machine import Pin


def init_buttons(button_pins, log=None):
    # GPIO0 is often BOOT; expansion-board user buttons may be on other GPIOs.
    buttons = []
    logger = log if log is not None else (lambda *_: None)

    for pin_num in button_pins:
        try:
            pin = Pin(pin_num, Pin.IN, Pin.PULL_UP)
        except Exception:
            try:
                pin = Pin(pin_num, Pin.IN)
            except Exception as exc:
                logger("Skipping button pin", pin_num, exc)
                continue

        idle_state = pin.value()
        buttons.append({"num": pin_num, "pin": pin, "idle": idle_state, "prev": idle_state})
        logger("Button GPIO", pin_num, "idle=", idle_state)

    if not buttons:
        raise RuntimeError("No valid button pins configured")

    logger("Button pins active:", [b["num"] for b in buttons])
    return buttons


def button_press_event(buttons, log=None):
    logger = log if log is not None else (lambda *_: None)

    for button in buttons:
        current_value = button["pin"].value()
        was_pressed = button["prev"] != button["idle"]
        is_pressed = current_value != button["idle"]
        button["prev"] = current_value
        if is_pressed and not was_pressed:
            logger("Button press on GPIO", button["num"])
            return True

    return False
