

#include <Arduino.h>
#include <Adafruit_Protomatter.h>
#include "LittleFS.h"
#include <vector>

using namespace std;

// RGB pins
uint8_t rgbPins[] = {
  25, // R1
  26, // G1
  27, // B1
  14, // R2
  12, // G2
  13  // B2
};

uint8_t addrPins[] = {
  23, // A
  19, // B
  5,  // C
  17  // D
};


#define latchPin 4
#define oePin  15
#define clockPin 16

Adafruit_Protomatter matrix(
  32, 4, 1, rgbPins, 4, addrPins, clockPin, latchPin, oePin, true);

uint8_t buffer[128];
uint64_t sizeOffile;
File badAppleData;
uint64_t curTime = 0;

void setup() {
  Serial.begin(9600);

  ProtomatterStatus status = matrix.begin();

  if (status != PROTOMATTER_OK) {
    Serial.print("Protomatter failed: ");
    Serial.println((int)status);
    while (1);
  }

  bool lfsStatus = LittleFS.begin(true);

  badAppleData = LittleFS.open("/BadAppleBin.bin", "rb");
  sizeOffile = badAppleData.size();
  
  if (!badAppleData || !lfsStatus) {
    Serial.println("File failed to open");
    return;
  }
  Serial.println("Size of file is " + sizeOffile);

  uint16_t toRead = 128;
  badAppleData.read(buffer, toRead);
  for (int i = 0; i < 128; i++) {
    Serial.print(buffer[i]);
  } 

  matrix.fillScreen(matrix.color565(255, 255, 255));


}

vector<uint8_t> IRAM_ATTR calculateFrameData() {
  vector<uint8_t> frameData;
  for(int i = 0; i < 128; i++) {
    uint8_t byte = buffer[i];
    for(int x = 0; x < 8; x++){
      uint8_t bit = (byte >> x) & 1;
      frameData.push_back(bit);
    }
  }
  return frameData;

}


// for 30fps 33 ms delay is ideal. 

void loop() {
  // if (sizeOffile > 0 && millis() - curTime > 33) {
  //   matrix.fillScreen(0);
  //   curTime = millis();
  //   Serial.println("FrameCount: " + matrix.getFrameCount());
  //   badAppleData.read(buffer, 128);
  //   vector<uint8_t> frameData = calculateFrameData();
  //    Serial.printf("FrameCount: %lu, framData size: %du", matrix.getFrameCount(), frameData.size());
  //   uint32_t count = 0;
  //   for(int x = 0; x < 32; x++) {
  //     for(int y = 0; y < 32; y++) {
  //       matrix.drawPixel(x, y, frameData[count] == 1 ? matrix.color565(255, 255, 255) : matrix.color565(0,0,0));
  //       count++;
  //     }
  //   }
  //   matrix.show();
  //   sizeOffile -= 128;

  // }

  
}