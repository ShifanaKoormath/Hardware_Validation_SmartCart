# Smart Cart Hardware Setup & Validation Guide

This guide explains how to **assemble the hardware and verify that everything works** before running the Smart Cart System.

Follow the steps **in order**.

---

# 1️⃣ Required Hardware

| Component       | Specification         | Quantity | Purpose                    |
| --------------- | --------------------- | -------- | -------------------------- |
| Load Cell       | 5kg or 10kg           | 1        | Measures weight change     |
| HX711 Amplifier | Standard module       | 1        | Amplifies load cell signal |
| Microcontroller | Arduino Uno / ESP32   | 1        | Reads HX711 and sends data |
| USB Webcam      | 720p or 1080p         | 1        | Captures product image     |
| USB Cable       | Compatible with board | 1        | Connects board to laptop   |
| Jumper Wires    | Male-Female           | Several  | Wiring connections         |

---

# 2️⃣ System Architecture

```
Product
   ↓
Load Cell
   ↓
HX711 Amplifier
   ↓
Microcontroller
   ↓
USB Serial
   ↓
Laptop (Python Smart Cart System)
   ↓
USB Webcam
```

---

# 3️⃣ Load Cell Wiring

Typical load cells have **4 wires**.

| Load Cell Wire | HX711 Pin |
| -------------- | --------- |
| Red            | E+        |
| Black          | E-        |
| White          | A-        |
| Green          | A+        |

Example connection:

```
Load Cell → HX711

Red   → E+
Black → E-
White → A-
Green → A+
```

Incorrect wiring is the **most common problem**, so verify carefully.

---

# 4️⃣ HX711 to Microcontroller Wiring

Example using Arduino or ESP32.

| HX711 | Microcontroller |
| ----- | --------------- |
| VCC   | 5V or 3.3V      |
| GND   | GND             |
| DT    | GPIO 3          |
| SCK   | GPIO 2          |

Example diagram:

```
HX711 → Microcontroller

VCC → 5V
GND → GND
DT  → Pin 3
SCK → Pin 2
```

Pins may be changed in firmware if needed.

---

# 5️⃣ Install Arduino IDE

Download Arduino IDE:

```
https://www.arduino.cc/en/software
```

Install and launch the application.

---

# 6️⃣ Install HX711 Library

In Arduino IDE:

```
Sketch → Include Library → Manage Libraries
```

Search for:

```
HX711
```

Install the library by **Bogde**.

---


# Clone the Validation Repo

Open terminal in a convenient directory and run:

git clone https://github.com/ShifanaKoormath/Hardware_Validation_SmartCart.git

Then enter it:

cd Hardware_Validation_SmartCart


# 7️⃣ Upload Test Firmware (Communication Test)

Open firmware:

```
firmware/arduino_serial_test/arduino_serial_test.ino
```

Steps:

1. Connect Arduino via USB
2. Select board
3. Select COM port
4. Click **Upload**

Open **Serial Monitor**.

Expected output:

```
Arduino OK
Arduino OK
Arduino OK
```

If this fails:

* Check USB cable
* Check COM port
* Check board selection

---

# 8️⃣ Test Load Cell + HX711

Upload firmware:

```
firmware/hx711_sensor_test/hx711_sensor_test.ino
```

Open **Serial Monitor**.

Expected behavior:

Numbers change when weight is applied.

Example:

```
84211
84240
84310
```

If numbers do not change:

Check:

* load cell wiring
* HX711 power
* HX711 pins

---

# 9️⃣ Test Python Serial Communication

Install dependency:

```
pip install pyserial
```

Run:

```
python python_tests/test_serial.py
```

Expected output:

```
Received: 84211
Received: 84240
Received: 84310
```

If this fails:

Edit the COM port inside the script.

---

# Test Weight Trigger Detection

Run:

python python_tests/test_weight_trigger.py

Now place and remove objects on the load cell.

Expected output:

ADD EVENT detected (+125 g)
REMOVE EVENT detected (-125 g)

If this works, the weight sensor is correctly producing Smart Cart events.

Why This Test Is Very Useful

Without this script you might see:

Weight readings change

but the system still fails because:

delta detection is unstable

This tool confirms that the load cell behaves exactly how the cart system expects.

# 🔟 Test Camera

Run:

```
python python_tests/test_camera.py
```

Expected:

A window opens showing the webcam feed.

Press **ESC** to close.

---

# 11️⃣ Camera Placement

Mount the webcam **above the cart platform**, facing downward.

Recommended layout:

```
Camera
  ↓
Product detection area
  ↓
Load cell platform
```

Recommended height:

```
25–40 cm above the platform
```

This ensures consistent color detection.

---

# 12️⃣ Run Smart Cart System

After all tests pass, run the Smart Cart project:

```
python main.py
```

---

# 13️⃣ Recommended Testing Order

Always verify hardware in this order:

```
1️⃣ Arduino communication
2️⃣ HX711 sensor reading
3️⃣ Python serial reading
4️⃣ Weight trigger detection
5️⃣ Camera test
6️⃣ Smart Cart system
```

Skipping steps can make debugging difficult.

---

# 14️⃣ When Reporting Problems

If the system does not work, provide:

1. Photo of wiring
2. Serial Monitor output
3. Python error message
4. Microcontroller type
5. COM port used

This information helps identify problems quickly.

---

# Summary

Once everything is working:

```
Product placed
      ↓
Load cell detects weight change
      ↓
HX711 sends signal
      ↓
Microcontroller sends serial data
      ↓
Python reads weight delta
      ↓
Camera captures product
      ↓
Smart Cart identifies product
```

This completes the **hardware validation stage**.
