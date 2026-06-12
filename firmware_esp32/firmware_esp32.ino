#include <DHT.h>

#define DHTPIN 4          // Digital signal pin assigned to DHT22 data line
#define DHTTYPE DHT22     // Sensor model verification flag mapping
#define SOIL_ADC_PIN 34   // Analog pin tracking soil resistive/capacitive inputs
#define TANK_ADC_PIN 35   // Analog pin measuring infrastructure water depths
#define RELAY_PUMP_PIN 25 // Digital control gate pin tied directly to relay coil drive

DHT dht(DHTPIN, DHTTYPE);

// Operational Automation Threshold Configurations Constants
const float MOISTURE_CRITICAL_LOW = 30.0;
const float TANK_RESERVE_LOW = 20.0;

void setup() {
    Serial.begin(115200);
    Serial.println(F("================================================"));
    Serial.println(F("Initializing IoT Smart Agriculture Sensor System Node..."));
    Serial.println(F("================================================"));
    
    dht.begin();
    
    pinMode(RELAY_PUMP_PIN, OUTPUT);
    // Safe default state initialization (HIGH = Relay Open/Pump OFF on active-low relays)
    digitalWrite(RELAY_PUMP_PIN, HIGH); 
}

void loop() {
    // Collect environmental weather metrics
    float current_temp = dht.readTemperature();
    float current_hum = dht.readHumidity();
    
    // Sample raw 12-bit ADC voltage conversions from edge pins (Range: 0 to 4095)
    int raw_soil = analogRead(SOIL_ADC_PIN);
    int raw_tank = analogRead(TANK_ADC_PIN);
    
    // Convert raw ADC bit counts into scalable, human-readable percentages
    float percent_moisture = (1.0 - ((float)raw_soil / 4095.0)) * 100.0;
    float percent_tank = ((float)raw_tank / 4095.0) * 100.0;
    
    // Edge-case error exception handler checking wire validation
    if (isnan(current_temp) || isnan(current_hum)) {
        Serial.println(F("[ERROR]: Hardware fault. Unable to read data frames over DHT digital data line."));
        delay(2000);
        return;
    }
    
    // Format and output metrics to the local serial console
    Serial.print(F("[TELEMETRY] Temp: ")); Serial.print(current_temp); Serial.print(F("°C | "));
    Serial.print(F("Hum: ")); Serial.print(current_hum); Serial.print(F("% | "));
    Serial.print(F("Moisture: ")); Serial.print(percent_moisture); Serial.print(F("% | "));
    Serial.print(F("Tank Status: ")); Serial.print(percent_tank); Serial.print(F("% -> "));
    
    // Closed-Loop Automation Decision Loop Rules Matrix Check
    if (percent_moisture < MOISTURE_CRITICAL_LOW) {
        if (percent_tank > TANK_RESERVE_LOW) {
            // Soil is dry and there is plenty of water: Turn the pump ON
            digitalWrite(RELAY_PUMP_PIN, LOW); // Pull logic level low to clamp mechanical coil loops
            Serial.println(F("PUMP STATE: [ON] -> Reason: Low Moisture Threshold Breached."));
        } else {
            // Soil is dry, but the tank is empty! Keep the pump OFF to protect it from damage.
            digitalWrite(RELAY_PUMP_PIN, HIGH);
            Serial.println(F("PUMP STATE: [OFF] -> Safety Interlock Triggered: Empty Water Reservoir."));
        }
    } else {
        // Soil moisture levels are healthy: Keep the pump OFF
        digitalWrite(RELAY_PUMP_PIN, HIGH);
        Serial.println(F("PUMP STATE: [OFF] -> Crop hydration target achieved."));
    }
    
    // 3-second delay loop pacing constraint
    delay(3000);
}