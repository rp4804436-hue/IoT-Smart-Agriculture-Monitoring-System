import numpy as np
import random
import datetime

class VirtualAgricultureField:
    def __init__(self):
        # Initial baseline parameters for the farm field
        self.base_temperature = 28.5
        self.base_humidity = 65.0
        self.soil_moisture = 45.0       # Percentage scale (0 - 100%)
        self.light_intensity = 450.0    # Ambient Light scale (Lux)
        self.water_tank_level = 85.0    # Storage Tank Capacity Percentage
        self.pump_status = "OFF"
        
    def calculate_next_state(self, manual_pump_override=None):
        """
        Calculates dynamic physics-based environmental trends over simulated time steps.
        """
        now = datetime.datetime.now()
        hour = now.hour
        
        # 1. Simulate ambient diurnal Light Cycle (Sinusoidal curve matching daylight hours)
        if 6 <= hour <= 18:
            self.light_intensity = min(1000.0, max(200.0, 800.0 * np.sin(np.pi * (hour-6)/12) + random.uniform(-50, 50)))
        else:
            self.light_intensity = max(10.0, random.uniform(5, 15))
            
        # 2. Simulate Ambient Temperature and Humidity shifts linked to solar radiation
        thermal_gain = (self.light_intensity / 1000.0) * 8.0
        self.temperature = self.base_temperature + thermal_gain + random.uniform(-0.5, 0.5)
        self.humidity = max(15.0, self.base_humidity - (thermal_gain * 3.0) + random.uniform(-1.0, 1.0))
        
        # 3. Process Control Actuation Logic (Autonomous vs Manual Override)
        if manual_pump_override is not None:
            controlled_state = manual_pump_override
        else:
            # Autonomous closed-loop feedback logic
            if self.soil_moisture < 30.0 and self.water_tank_level > 15.0:
                controlled_state = "ON"
            else:
                controlled_state = "OFF"
                
        self.pump_status = controlled_state
        
        # 4. Apply State Deltas based on Actuator State
        if self.pump_status == "ON":
            # Activated irrigation loops increase soil moisture profile and deplete storage tank capacity
            self.soil_moisture = min(100.0, self.soil_moisture + random.uniform(4.5, 7.0))
            self.water_tank_level = max(0.0, self.water_tank_level - random.uniform(2.0, 3.5))
        else:
            # Natural depletion via crop evapotranspiration
            evaporation_rate = (self.temperature / 30.0) * 0.8
            self.soil_moisture = max(0.0, self.soil_moisture - evaporation_rate)
            # Tank slowly refills over time from a simulated structural well mains supply link
            self.water_tank_level = min(100.0, self.water_tank_level + random.uniform(0.1, 0.4))
            
        # 5. Collate Alert Exception Matrices
        alerts = []
        if self.soil_moisture < 30.0:
            alerts.append("CRITICAL: Low Soil Moisture Detected! Crop Stress Active.")
        if self.water_tank_level < 20.0:
            alerts.append("WARNING: Low Irrigation Supply Tank Level! System Protection Active.")
        if self.temperature > 38.0:
            alerts.append("NOTICE: Excessive Environmental Microclimate Heat Flagged.")
            
        return {
            "timestamp": now.strftime("%Y-%m-%d %H:%M:%S"),
            "temperature": round(self.temperature, 2),
            "humidity": round(self.humidity, 2),
            "soil_moisture": round(self.soil_moisture, 2),
            "light_intensity": round(self.light_intensity, 2),
            "water_tank_level": round(self.water_tank_level, 2),
            "pump_status": self.pump_status,
            "alerts": alerts
        }