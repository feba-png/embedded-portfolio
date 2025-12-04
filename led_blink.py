import time

led = False

for i in range(10):
    led = not led
    print("LED is ON" if led else "LED is OFF")
    time.sleep(1)