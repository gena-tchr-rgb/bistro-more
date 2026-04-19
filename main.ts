radio.onReceivedValue(function (name, value) {
    if (name == "TDS") {
        if (value > 500) {
            basic.showIcon(IconNames.Sad)
        } else {
            basic.showIcon(IconNames.Happy)
        }
    }
})
let TDS = 0
let temperature = 0
radio.setGroup(180)
basic.forever(function () {
    TDS = pins.analogReadPin(AnalogPin.P0)
    temperature = dstemp.celsius(DigitalPin.P1)
    basic.pause(5000)
    radio.sendValue("TDS", TDS)
    radio.sendValue("Temp", temperature)
})
