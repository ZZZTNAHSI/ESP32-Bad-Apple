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
  32, // total width in pixels
  1, // how many bytes are used for each pixel (bad apple is black and white so this saves ram)
  1, // number of matricies chained together
  rgbPins, 
  4, // how many row select / address pins there are
  addrPins, 
  clockPin, 
  latchPin, 
  oePin, 
  true // set to true so matrix is double buffered so animation doesn't tear. 
);

#define LED_MATRX_WIDTH 32
#define LED_MATRX_HEIGHT 32
#define BYTES_PER_FRAME 128
#define DELAY 33
// buffer used to read from .bin file
uint8_t buffer[BYTES_PER_FRAME];
uint64_t sizeOffile;
File badAppleData;
uint64_t curTime = 0;



void setup() {
  // setting up matrix, littlefs and serial monitor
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
    while(1);
  }
  Serial.printf("Size of the file: %lu",sizeOffile);

}

// adafruit says all functions that are used for matrix might need to be put into ram hence the IRAM_ATTR attribute
vector<uint8_t> IRAM_ATTR calculateFrameData() {
  vector<uint8_t> frameData;
  /* 
  Each frame is 128 bytes inside of the .bin file, this unpacks those 128 bytes into the 1's and 0's needed for the display 
  led matrix dimensions: 32 x 32 = 1024 unique leds
  128 bytes * 8 = 1024 unique bits
  each bit corresponds to a led
  */
  for(int i = 0; i < BYTES_PER_FRAME; i++) {
    uint8_t byte = buffer[i];
    for(int x = 0; x < 8; x++){
      // extract each bit from byte and push to vector
      uint8_t bit = (byte >> (7 - x)) & 1;
      frameData.push_back(bit);
    }
  }
  return frameData;

}



void loop() {
  // for 30fps 33 ms delay is ideal. 
    if (sizeOffile > 0 && millis() - curTime > DELAY) {
      // wipe screen in case pixels from last frame still persist
      matrix.fillScreen(0);
      curTime = millis();
      badAppleData.read(buffer, BYTES_PER_FRAME);
      vector<uint8_t> frameData = calculateFrameData();
      uint32_t count = 0;
      
      for(int x = 0; x < LED_MATRX_WIDTH; x++) {
        for(int y = 0; y < LED_MATRX_HEIGHT; y++) {
          // sets each pixel, 0 for nothing and 1 for pure white
          matrix.drawPixel(x, y, frameData[count] == 1 ? matrix.color565(255, 255, 255) : matrix.color565(0,0,0));
          count++;
        }
      }

      // push pixels to the matrix 
      matrix.show();

      // used to check if the animation is complete, when sizeOffile reaches 0 the program knows its done, 
      // subtracts 128 because it reads 128 bytes per frame
      sizeOffile -= BYTES_PER_FRAME;

    }
    if (sizeOffile <= 0){
      badAppleData.close();
      Serial.println("Animation complete!");
    }

}