
# Hand Movement Controlled Servo

This project uses hand movement to control a servo motor. The idea is to detect the position or movement of the hand and convert that movement into an angle for the servo.

I made this project to explore the connection between **computer vision and hardware**, where a simple hand gesture can be used to control a physical motor.

## How It Works

The basic working process is:

1. A camera captures the hand movement.
2. Hand landmarks are detected using a hand-tracking system.
3. The hand position is converted into a value or angle.
4. That value is sent to the microcontroller.
5. The servo motor moves according to the detected hand movement.

## Components Used

* Arduino
* Servo Motor
* Webcam/Camera
* Jumper Wires
* Computer/Laptop

## Technologies Used

* Python
* OpenCV
* MediaPipe
* Arduino
* C/C++

## Features

* Real-time hand movement detection
* Controls servo movement using hand position
* Combines computer vision with hardware
* Simple real-time interaction

## How to Run

1. Connect the servo motor to the Arduino.
2. Upload the Arduino code to the board.
3. Connect the Arduino to your computer.
4. Install the required Python libraries.
5. Run the Python hand-tracking program.
6. Move your hand in front of the camera and watch the servo respond.

## What I Learned

This project helped me understand how **hand tracking, coordinate mapping, serial communication, and servo control** can work together. It was also a good introduction to connecting a Python computer-vision program with physical hardware.

## Author

**Shubham Prasad**
