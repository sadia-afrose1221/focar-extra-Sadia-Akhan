import time

# আপনার FoCar হার্ডওয়্যার অনুযায়ী নিচের পিন/লাইব্রেরি ফাংশনগুলো সামঞ্জস্য করে নেবেন
def move_forward(duration):
    print(f"Driving forward for {duration} seconds")
    time.sleep(duration)

def turn_left(duration):
    print(f"Turning left for {duration} seconds")
    time.sleep(duration)

def turn_right(duration):
    print(f"Turning right for {duration} seconds")
    time.sleep(duration)

def stop(duration=1):
    print(f"Stopping for {duration} seconds")
    time.sleep(duration)

def led_on():
    print("LED ON")

def led_off():
    print("LED OFF")

def flash_led(times=3, interval=0.3):
    for _ in range(times):
        led_on()
        time.sleep(interval)
        led_off()
        time.sleep(interval)