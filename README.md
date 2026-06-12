# IoT-Enabled Smart Agriculture Monitoring System

An industry-ready, end-to-end cyber-physical automation platform designed to optimize agricultural water resource use and protect crop health. It combines responsive edge-threshold processing with real-time analytics web dashboards.



## 📌 Core Problem Solved
Traditional crop management relies on static calendar schedules or visual estimation, leading to massive resource waste from over-irrigation or crop damage from under-watering. This system addresses those problems through automated, data-driven closed-loop irrigation systems, which save water resources while protecting industrial water pumps from dry-running damage.

## 🛠️ Complete System Features
- **Closed-Loop Edge Control Automation:** Runs local programmatic feedback logic that automatically activates or deactivates irrigation valves based on real-time soil moisture values.
- **Dry-Run Equipment Protection Safety Interlock:** Features a hardware protection safety matrix that keeps the pump turned off if irrigation tank supply reservoirs drop under $20\%$.
- **High-Fidelity Environment Emulator Engine:** Includes a robust math model running in Python that simulates realistic ambient diurnal day/night cycles, seasonal light shifts, and crop evapotranspiration patterns.
- **Interactive Time-Series Presentation Dashboard:** Displays system health, active alert statuses, and live hydraulic performance trends through interactive Plotly graphs.
- **![Real-time IoT Dashboard Analytics](images/dashboard_screenshot.png).

## 🏗️ Technical Architecture Layout Diagram
- **Perception Layer:** DHT22 Temperature/Air Humidity, Capacitive Soil Moisture Probes, Ultrasonic Tank Level Indicators.
- **Processing Engine:** C++ Embedded ESP32 Core Controller / Python 3.12 Virtual Farm Engine.
- **Actuation Matrix:** 5V Optocoupled Isolated Relay driving a 12V DC Fluid Pump.
- **Application Layer:** Streamlit Dashboard GUI presenting automated operational log files.

## 🚀 Quick Local Deployment Guide

### 1. Clone the Project Repository Structure
```bash
git clone [https://github.com/YOUR_USERNAME/iot-smart-agriculture-monitoring-system.git](https://github.com/YOUR_USERNAME/iot-smart-agriculture-monitoring-system.git)
cd iot-smart-agriculture-monitoring-system