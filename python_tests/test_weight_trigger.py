import serial
import time

PORT = "COM3"      # change if needed
BAUD = 9600

NOISE_THRESHOLD = 5

print("Connecting to weight sensor...\n")

ser = serial.Serial(PORT, BAUD)
time.sleep(2)

last_weight = None

print("Place or remove an item from the load cell.\n")

while True:

    try:

        line = ser.readline().decode().strip()

        if not line:
            continue

        current_weight = float(line)

        if last_weight is None:
            last_weight = current_weight
            continue

        delta = current_weight - last_weight

        if abs(delta) < NOISE_THRESHOLD:
            continue

        if delta > 0:
            print(f"ADD EVENT detected (+{round(delta,2)} g)")
        else:
            print(f"REMOVE EVENT detected ({round(delta,2)} g)")

        last_weight = current_weight

    except ValueError:
        continue