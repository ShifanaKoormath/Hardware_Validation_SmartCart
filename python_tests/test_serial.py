import serial

PORT = "COM3"   # change if needed
BAUD = 9600

ser = serial.Serial(PORT, BAUD)

print("Listening to Arduino...\n")

while True:
    line = ser.readline().decode().strip()
    print("Received:", line)