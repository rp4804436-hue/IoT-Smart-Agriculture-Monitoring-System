# Hardware Routing Structural Blueprint Specs

This document acts as the wiring guide for assembly setups.

### Microcontroller Node System Infrastructure Map
* **MCU Core Profile Architecture:** ESP32 Development Node (30-Pin layout module standard variant)
* **System Logic Rails Voltage Limit:** 3.3V DC (Provided through on-board linear low-dropout voltage regulators)

### Operational Pin Interconnect Maps
1. **DHT22 Weather Probe:**
   - VCC Pins Line -> ESP32 3.3V Rail
   - Data Signals Output Pin -> ESP32 General Purpose Digital Input IO Channel 4
   - Ground Pin -> System Structural Ground Link (GND)
   - *Note Requirement:* Place a physical 10k Ohm pull-up resistor directly between the VCC supply and Data Line rails to eliminate random floating wire logic anomalies.

2. **Capacitive Soil Moisture Probe V1.2:**
   - Power Line Pin -> 3.3V Core Power Rail
   - Analog Signals Out Pin -> ESP32 ADC Channel Pin IO 34
   - Ground Pin Line -> System Structural Ground Link (GND)

3. **5V Optocoupled Relay Board Module:**
   - Logic Module Input (IN) -> ESP32 Digital General Output Pin IO 25
   - VCC Board Supply -> ESP32 External 5V Power Supply Node Line
   - GND Node Line -> Shared System Ground Ground (GND)