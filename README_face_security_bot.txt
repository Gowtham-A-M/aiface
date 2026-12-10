FACE RECOGNITION SECURITY BOT - SETUP GUIDE

WIRING (Arduino Uno compatible board, e.g. Maker UNO)
  IR sensor   VCC -> 5V    GND -> GND    OUT -> D2
  Servo       Red -> 5V    Brown/Black -> GND    Orange/Yellow -> D9
  Green LED   long leg -> D5 (through a 220 ohm resistor), short leg -> GND
  Red LED     long leg -> D6 (through a 220 ohm resistor), short leg -> GND
  Buzzer      + -> D7      - -> GND
  Camera      USB webcam plugged into the laptop
  Board       USB cable to the laptop (this carries the serial data)

If your Maker board has 3-pin ports (signal, power, ground), plug each part
into a port and use that port's signal pin number in the .ino file.

STEPS
  1. Open face_security_bot.ino in Arduino IDE, choose your board and port, Upload.
  2. On the laptop install: pip install opencv-python face_recognition pyserial
     (face_recognition needs dlib. If install fails, install CMake first.)
  3. Create a folder named known_faces next to face_security_bot.py and put one
     clear front-facing photo per allowed person (name.jpg).
  4. Open face_security_bot.py and change PORT to your board's port.
  5. Run: python face_security_bot.py
  6. Stand in front of the IR sensor and look at the camera.
       Known face   -> green LED on, door servo opens for 4 seconds
       Unknown face -> red LED on, buzzer beeps 3 times

TESTING TIPS
  - Test the servo, LEDs and buzzer first by typing K or U in the Arduino
    Serial Monitor (9600 baud).
  - If the IR sensor never triggers, change LOW to HIGH in the .ino file.
  - Servo angles: change DOOR_OPEN and DOOR_CLOSED to fit your cardboard door.
  - If it accepts wrong people, lower TOLERANCE in the .py file (for example 0.45).
