import time
from pynput import keyboard
import serial

SERIAL_PORT = 'COM5'
BAUD_RATE = 9600

arduino = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
time.sleep(2)  # Wait for Arduino to reset after connecting

# Track currently held keys
held_keys = set()
pin9_on = False
pin10_on = False

print(
    "Connected to COM5! Hold 'A' (Pin 10), 'D' (Pin 9), 'W' (Both), or 'ESC'"
    ' to quit.'
)


def update_pins():
  global pin9_on, pin10_on

  # Pin 9 should be on if 'd' or 'w' is held
  target_pin9 = 'd' in held_keys or 'w' in held_keys
  # Pin 10 should be on if 'a' or 'w' is held
  target_pin10 = 'a' in held_keys or 'w' in held_keys

  if target_pin9 != pin9_on:
    pin9_on = target_pin9
    arduino.write(b'D' if pin9_on else b'd')
    print(f"Pin 9 {'ON' if pin9_on else 'OFF'}")

  if target_pin10 != pin10_on:
    pin10_on = target_pin10
    arduino.write(b'A' if pin10_on else b'a')
    print(f"Pin 10 {'ON' if pin10_on else 'OFF'}")


def on_press(key):
  try:
    if key.char:
      k = key.char.lower()
      if k in ('a', 'd', 'w') and k not in held_keys:
        held_keys.add(k)
        update_pins()
  except AttributeError:
    pass


def on_release(key):
  if key == keyboard.Key.esc:
    held_keys.clear()
    update_pins()  # Turns both pins off cleanly
    arduino.close()
    print('Disconnected.')
    return False

  try:
    if key.char:
      k = key.char.lower()
      if k in held_keys:
        held_keys.remove(k)
        update_pins()
  except AttributeError:
    pass


with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
  listener.join()
