"""Simple MicroPython test project for OTA/GitHub deploy testing."""
import machine
import time

led = machine.Pin(2, machine.Pin.OUT)

while True:
    led.value(not led.value())
    time.sleep(1)
