#include "HX711.h"

#define DT 3
#define SCK 2

HX711 scale;

void setup() {
  Serial.begin(9600);
  scale.begin(DT, SCK);
}

void loop() {

  if (scale.is_ready()) {

    long reading = scale.read();
    Serial.println(reading);

  } else {

    Serial.println("HX711 not found");

  }

  delay(500);
}