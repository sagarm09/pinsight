/*
 * PinSight BLE Controller Pod - prototype firmware (Rev A)
 *
 * Hardware: ESP32-WROOM-32 DevKit (30-pin, Micro-USB), GY-521 MPU6050,
 * 0.96-in SSD1306 I2C OLED, two momentary buttons.
 *
 * This firmware is supplied as an initial, unvalidated prototype. It has not
 * been flashed to a physical board or bench-tested yet. The MPU6050 is a
 * 6-axis IMU without a magnetometer: this code reports pitch/roll estimates,
 * not absolute compass heading or geographic target coordinates.
 *
 * Power: regulated 5 V USB into the development board's Micro-USB port.
 * Do not connect a raw lithium cell directly to the board. Use a certified,
 * regulated USB supply/power bank for bench testing.
 */
#include <Arduino.h>
#include <Wire.h>
#include <Adafruit_MPU6050.h>
#include <Adafruit_Sensor.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>
#include <BLEDevice.h>
#include <BLEServer.h>
#include <BLEUtils.h>
#include <BLE2902.h>

#ifndef PINSIGHT_NODE_NAME
#define PINSIGHT_NODE_NAME "PINSIGHT-A"
#endif
#ifndef PINSIGHT_ROLE
#define PINSIGHT_ROLE "OBSERVER A"
#endif

static constexpr int PIN_SDA = 21;
static constexpr int PIN_SCL = 22;
static constexpr int PIN_MARK = 32;  // button to GND, INPUT_PULLUP
static constexpr int PIN_CLEAR = 33; // button to GND, INPUT_PULLUP
static constexpr uint8_t OLED_ADDRESS = 0x3C;
static constexpr uint32_t TELEMETRY_INTERVAL_MS = 250;
static constexpr uint32_t DEBOUNCE_MS = 45;

static const char *SERVICE_UUID = "7b6f1000-5a4d-4e5a-8d7a-50494e534947";
static const char *EVENT_UUID   = "7b6f1001-5a4d-4e5a-8d7a-50494e534947";

Adafruit_MPU6050 mpu;
Adafruit_SSD1306 display(128, 64, &Wire, -1);
BLECharacteristic *eventCharacteristic = nullptr;
volatile bool bleConnected = false;
uint32_t lastTelemetry = 0;
uint32_t lastMarkChange = 0;
uint32_t lastClearChange = 0;
int lastMarkState = HIGH;
int lastClearState = HIGH;
float pitchDeg = 0.0f;
float rollDeg = 0.0f;
bool mpuReady = false;
bool oledReady = false;

class PinSightServerCallbacks : public BLEServerCallbacks {
  void onConnect(BLEServer *) override { bleConnected = true; }
  void onDisconnect(BLEServer *server) override {
    bleConnected = false;
    server->startAdvertising();
  }
};

void notifyJson(const String &payload) {
  if (!eventCharacteristic || !bleConnected) return;
  eventCharacteristic->setValue(payload.c_str());
  eventCharacteristic->notify();
}

void updateDisplay() {
  if (!oledReady) return;
  display.clearDisplay();
  display.setTextColor(SSD1306_WHITE);
  display.setTextSize(1);
  display.setCursor(0, 0);
  display.println("PINSIGHT / NODE");
  display.println(PINSIGHT_ROLE);
  display.println(bleConnected ? "BLE: CONNECTED" : "BLE: ADVERTISING");
  display.println(mpuReady ? "IMU: READY" : "IMU: NOT FOUND");
  display.print("Pitch: "); display.print(pitchDeg, 1); display.println(" deg");
  display.print("Roll : "); display.print(rollDeg, 1); display.println(" deg");
  display.println("MARK = share event");
  display.println("CLEAR = clear event");
  display.display();
}

void readImu() {
  if (!mpuReady) return;
  sensors_event_t accel, gyro, temp;
  mpu.getEvent(&accel, &gyro, &temp);
  // Static tilt estimate from accelerometer only. It is not a calibrated
  // heading solution and can be disturbed by movement/linear acceleration.
  const float ax = accel.acceleration.x;
  const float ay = accel.acceleration.y;
  const float az = accel.acceleration.z;
  rollDeg = atan2f(ay, az) * 180.0f / PI;
  pitchDeg = atan2f(-ax, sqrtf(ay * ay + az * az)) * 180.0f / PI;
}

void setupBle() {
  BLEDevice::init(PINSIGHT_NODE_NAME);
  BLEServer *server = BLEDevice::createServer();
  server->setCallbacks(new PinSightServerCallbacks());
  BLEService *service = server->createService(SERVICE_UUID);
  eventCharacteristic = service->createCharacteristic(
    EVENT_UUID,
    BLECharacteristic::PROPERTY_READ | BLECharacteristic::PROPERTY_NOTIFY
  );
  eventCharacteristic->addDescriptor(new BLE2902());
  eventCharacteristic->setValue("{\"event\":\"READY\"}");
  service->start();
  BLEAdvertising *advertising = BLEDevice::getAdvertising();
  advertising->addServiceUUID(SERVICE_UUID);
  advertising->setScanResponse(true);
  BLEDevice::startAdvertising();
}

void setup() {
  Serial.begin(115200);
  pinMode(PIN_MARK, INPUT_PULLUP);
  pinMode(PIN_CLEAR, INPUT_PULLUP);
  Wire.begin(PIN_SDA, PIN_SCL);

  oledReady = display.begin(SSD1306_SWITCHCAPVCC, OLED_ADDRESS);
  if (oledReady) {
    display.clearDisplay();
    display.setTextColor(SSD1306_WHITE);
    display.setTextSize(1);
    display.setCursor(0, 0);
    display.println("PinSight booting...");
    display.display();
  }

  mpuReady = mpu.begin(0x68, &Wire);
  if (mpuReady) {
    mpu.setAccelerometerRange(MPU6050_RANGE_4_G);
    mpu.setGyroRange(MPU6050_RANGE_500_DEG);
    mpu.setFilterBandwidth(MPU6050_BAND_21_HZ);
  }

  setupBle();
  updateDisplay();
  Serial.printf("PinSight %s ready. OLED=%s IMU=%s\n",
    PINSIGHT_NODE_NAME, oledReady ? "yes" : "no", mpuReady ? "yes" : "no");
}

void loop() {
  const uint32_t now = millis();
  const int markState = digitalRead(PIN_MARK);
  const int clearState = digitalRead(PIN_CLEAR);

  if (markState != lastMarkState && (now - lastMarkChange) > DEBOUNCE_MS) {
    lastMarkChange = now;
    lastMarkState = markState;
    if (markState == LOW) {
      readImu();
      String msg = String("{\"event\":\"MARK\",\"role\":\"") + PINSIGHT_ROLE +
        "\",\"pitch_deg\":" + String(pitchDeg, 2) +
        ",\"roll_deg\":" + String(rollDeg, 2) + "}";
      notifyJson(msg);
      Serial.println(msg);
    }
  }

  if (clearState != lastClearState && (now - lastClearChange) > DEBOUNCE_MS) {
    lastClearChange = now;
    lastClearState = clearState;
    if (clearState == LOW) {
      const String msg = String("{\"event\":\"CLEAR\",\"role\":\"") + PINSIGHT_ROLE + "\"}";
      notifyJson(msg);
      Serial.println(msg);
    }
  }

  if (now - lastTelemetry >= TELEMETRY_INTERVAL_MS) {
    lastTelemetry = now;
    readImu();
    String msg = String("{\"event\":\"TELEMETRY\",\"role\":\"") + PINSIGHT_ROLE +
      "\",\"pitch_deg\":" + String(pitchDeg, 2) +
      ",\"roll_deg\":" + String(rollDeg, 2) +
      ",\"imu_ok\":" + (mpuReady ? "true" : "false") + "}";
    notifyJson(msg);
    updateDisplay();
  }
  delay(5);
}
