# Production Node System Failure Triage Analysis Blueprint

This guide helps you troubleshoot common errors when running the system.

### Triage Use Case 1: Streamlit Dashboard Execution Path Errors (`ModuleNotFoundError`)
* **Root Operational Cause:** The script is running outside your local Python virtual environment, causing it to miss the required third-party libraries.
* **Resolution Protocol Steps:**
    1. Look at your terminal prompt and ensure the environment label tag `(venv)` is explicitly visible before your execution path.
    2. If it is missing, run `source venv/bin/activate` (Mac/Linux) or `.\venv\Scripts\activate` (Windows PowerShell) to reload your virtual environment context layer.

### Triage Use Case 2: ESP32 Terminal Outputs `[ERROR]: Hardware fault...` Continuous Warning Blocks
* **Root Operational Cause:** The microcontroller cannot read data from the DHT22 sensor due to a bad data pin configuration or a loose wire connection.
* **Resolution Protocol Steps:**
    1. Check your wire connections and ensure the sensor data line matches the hardware address pin defined in your code (`GPIO 4`).
    2. Confirm you placed a physical 10k Ohm pull-up resistor between the DHT data line and the VCC rail to stabilize the digital signal transmission logic loops.