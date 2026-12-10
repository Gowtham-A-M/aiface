// Face Recognition Security Bot - Arduino side
// Works on Arduino Uno compatible boards (Maker UNO, Nano, etc.)
// Laptop sends 'K' (known face) or 'U' (unknown face) over USB serial.
// Board sends 'P' when the IR sensor sees a person.

#include <Servo.h>

const int IR_PIN    = 2;   // IR sensor OUT
const int GREEN_LED = 5;   // known face
const int RED_LED   = 6;   // unknown face
const int BUZZER    = 7;   // alarm
const int SERVO_PIN = 9;   // door servo

const int DOOR_CLOSED = 0;    // servo angle when door is closed
const int DOOR_OPEN   = 90;   // servo angle when door is open
const unsigned long PING_GAP = 5000;  // wait between person alerts (ms)

Servo doorServo;
unsigned long lastPing = 0;

void setup() {
  Serial.begin(9600);
  pinMode(IR_PIN, INPUT);
  pinMode(GREEN_LED, OUTPUT);
  pinMode(RED_LED, OUTPUT);
  pinMode(BUZZER, OUTPUT);
  doorServo.attach(SERVO_PIN);
  doorServo.write(DOOR_CLOSED);
}

void loop() {
  // Most IR modules give LOW when something is in front of them.
  // If yours works the opposite way, change LOW to HIGH.
  if (digitalRead(IR_PIN) == LOW && millis() - lastPing > PING_GAP) {
    Serial.println("P");
    lastPing = millis();
  }

  if (Serial.available() > 0) {
    char c = Serial.read();
    if (c == 'K') accessGranted();
    else if (c == 'U') accessDenied();
  }
}

void accessGranted() {
  digitalWrite(GREEN_LED, HIGH);
  doorServo.write(DOOR_OPEN);
  delay(4000);                 // door stays open 4 seconds
  doorServo.write(DOOR_CLOSED);
  digitalWrite(GREEN_LED, LOW);
}

void accessDenied() {
  digitalWrite(RED_LED, HIGH);
  for (int i = 0; i < 3; i++) {
    digitalWrite(BUZZER, HIGH);
    delay(300);
    digitalWrite(BUZZER, LOW);
    delay(200);
  }
  delay(1000);
  digitalWrite(RED_LED, LOW);
}
