def on_received_value(name, value):
    if name == "TDS":
        if value > 500:
            basic.show_icon(IconNames.SAD)
        else:
            basic.show_icon(IconNames.HAPPY)
radio.on_received_value(on_received_value)

TDS = 0
temperature = 0
radio.set_group(180)

def on_forever():
    global TDS, temperature
    TDS = pins.analog_read_pin(AnalogPin.P0)
    temperature = dstemp.celsius(DigitalPin.P1)
    basic.pause(5000)
    radio.send_value("TDS", TDS)
    radio.send_value("Temp", temperature)
basic.forever(on_forever)
