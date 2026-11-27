from time import sleep
from machine import PWM, Pin

# Pico W -> Motor Controller connections
# GP28 -> E1 (PWM), GP27 -> M1 (Direction)
# GP26 -> E2 (PWM), GP22 -> M2 (Direction)
e1 = PWM(Pin(28))
m1 = Pin(27, Pin.OUT)
e2 = PWM(Pin(26))
m2 = Pin(22, Pin.OUT)

e1.freq(1000)
e2.freq(1000)

# Pico W onboard LED
led = Pin("LED", Pin.OUT)

DEFAULT_SPEED = 45000
TURN_SPEED = 42000


def move_forward(duration, speed=DEFAULT_SPEED):
  """Drive the FoCar forward for the given duration."""
  m1.value(0)
  m2.value(0)
  e1.duty_u16(speed)
  e2.duty_u16(speed)
  sleep(duration)
  stop(0.2)


def turn_right(duration, speed=TURN_SPEED):
  """Turn the FoCar right for the given duration."""
  m1.value(0)
  m2.value(1)
  e1.duty_u16(speed)
  e2.duty_u16(speed)
  sleep(duration)
  stop(0.2)


def stop(duration=1):
  """Stop the FoCar motors for the given duration."""
  e1.duty_u16(0)
  e2.duty_u16(0)
  m1.value(0)
  m2.value(0)
  sleep(duration)


def flash_led(times=3, interval=0.3):
  """Flash the onboard LED a specified number of times."""
  for _ in range(times):
    led.on()
    sleep(interval)
    led.off()
    sleep(interval)