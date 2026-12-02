# esp32-smart-door-lock-project
This is the project built in my fifth semester of my engineering 
 # ESP32 Smart Door Lock System

 disclamer= the project was made in hurry within a week of discusson so the project can have few errors not in coding but in scamatic so chill.

## Project Overview 

The ESP32 Smart Door Lock is an IoT-based electronic access control system designed to provide secure, convenient, and intelligent door locking and unlocking.

The system uses an ESP32 microcontroller to control an electronic door lock mechanism, manage access through a wireless interface, and monitor door activity using connected sensors.

It can operate as a standalone access control system using its own Wi-Fi access point, allowing users to connect directly to the device and control the door without requiring an external Wi-Fi network and the user name admin password related can be setup via web browser.

## Key Features

- **Wireless Access Control:** Control the door lock through a Wi-Fi-enabled interface.
- **Standalone Wi-Fi Access Point:** ESP32 creates its own Wi-Fi network for direct access.
- **Electronic Lock Control:** 12v solenoid locking and unlocking mechanism.
- **Motion Detection:** PIR sensor for detecting movement near the door for deep sleep and wakeup.
- **Physical Reset:** Dedicated hardware reset functionality.
- **Status Indicator:** LED indication for system status and operation.
- **Embedded Control:** ESP32 handles sensor inputs, access requests, and lock operations.
- can be open via 4x4 matrix keypad.

## Hardware Components

- ESP32 development board
- 12v solenoid  door lock
- PIR motion sensor
- Status LED
- Reset button
- 4x4 keypad
- Door entry sensor
- Power supply
- buzzer
- -battery

## GPIO Configuration

GPIO are configures as in the scamatic digram and code.


## Working Principle

1. The ESP32 initializes its wireless access point.
2. Users connect to the ESP32 network to setup admin and password.
3. Access requests are processed by the microcontroller.
4. The solenoid changes position to lock or unlock the door.
5. Sensors monitor motion and door activity.
6. The status LED provides visual feedback.
7. uses multi tasking  by using thread library

## Technologies Used

- ESP32
- micro python
- Thony ide
- Wi-Fi communication
- GPIO interfacing
- PIR motion detection
- Deep sleep and pir wakeup
- solenoid

## Project Objective

The main objective is to develop a low-cost, compact, and customizable smart door access control system using embedded electronics and wireless communication that can be locked unlocked via different modes.

This project demonstrates the integration of microcontrollers, sensors, actuators, and wireless networking in a practical IoT application.

