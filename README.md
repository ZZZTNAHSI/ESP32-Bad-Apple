# ESP32 Bad Apple

⚠️AI WAS NOT USED IN THE CREATION OF THE CODE⚠️

[Watch it here](https://www.youtube.com/watch?v=W_RBGxRrnXM)

Using the ESP32, I project the Bad Apple!! music video onto a 32x32 LED matrix. The data for the music video is compressed and stored on the ESP32's flash and replayed. 

## How It Works

### 1. Video Compression
 - Each pixel represents a 1 or 0; every 8 bits get converted into a number which is stored as a byte in the generated `FrameData.bin` file. 
```
 One frame of 32x32 video: 1024 bytes

 BUT the video is purely black and white.

 space = 0
 _ = 1

 _   _ __ = 8 bytes
 1001011 <-- gets converted into an integer of one byte

 This unsigned integer (in this case 75) gets stored as one byte compared to 8, so it's 8x more efficient. 
 
 ```
### 2. ESP32 Playback

- `Main.cpp` then reads that compressed `FrameData.bin` file and decompresses the file so it gets the full frame data. It then writes to each pixel on the matrix and draws the frame. 
- The original video is 30 fps, so we do this every ~33 milliseconds. 

## Hardware Requirements

-   [ESP32](amazon.com/Hosyond-Development-Bluetooth-Microcontroller-Compatible/dp/B09XDMVS9N/ref=sr_1_2_sspa?crid=GFGYN7TG8VPD&dib=eyJ2IjoiMSJ9.NL4l7QxaUsB1umXRGPimUSC_TMeI2IPEewD6yJmVgaNLRxxVQvHyEq8_BN-YU7wfXxUFdbtzkWFVTvl7mxRK9xRAJv2DTA_V96ioXNyPt7lmVK0JDruicUwh34uxLvvlml_NxqLr4CtcdX0MnYpyO5_G7PpWr17vLpK_mQ0yzw1KHi_lcovrX-3sCMNpmpdQYGH91AmYGzs1oAsM0_wNyfPZf4BtPhrzDyHpbuo6suoJEB0UbEUCldd5SfyuBrRgd5-XJG4fdm0p341DeH97VVPWkMn7rz_LcQdRDSWLf84.3EbWPVgb9HAUBc5IqHO-IUaCJzz5SXFwyHw6Ri3fAZ4&dib_tag=se&keywords=esp32&qid=1783372721&refinements=p_36%3A-1300&rnid=386442011&s=electronics&sprefix=esp%2Celectronics%2C192&sr=1-2-spons&sp_csd=d2lkZ2V0TmFtZT1zcF9hdGY&psc=1)
-   [32x32 LED matrix](https://www.adafruit.com/product/607)
-   [5V power supply](https://www.adafruit.com/product/1466)
-   [2.1mm jack](https://www.adafruit.com/product/368)
-   Jumper wires, breadboard, and a micro-USB cable

## Wiring / Pinout

The following pins are used to connect the ESP32 to the HUB75 connector on the LED matrix. These are defined in `main.cpp`.

| ESP32 Pin | Matrix (HUB75) | Description      |
| :-------- | :------------- | :--------------- |
| `25`      | `R1`           | Red Data Top     |
| `26`      | `G1`           | Green Data Top   |
| `27`      | `B1`           | Blue Data Top    |
| `14`      | `R2`           | Red Data Bottom  |
| `12`      | `G2`           | Green Data Bottom|
| `13`      | `B2`           | Blue Data Bottom |
| `23`      | `A`            | Address A        |
| `19`      | `B`            | Address B        |
| `5`       | `C`            | Address C        |
| `17`      | `D`            | Address D        |
| `16`      | `CLK`          | Clock            |
| `4`       | `LAT`          | Latch            |
| `15`      | `OE`           | Output Enable    |
| `GND`     | `GND`          | Ground           |


## Setup & Installation

1.  **Clone the Repository**:
    ```bash
    git clone https://github.com/zzztnahsi/esp32-bad-apple.git
    cd esp32-bad-apple
    ```

2.  **Open in PlatformIO**:
    -   Open the project folder in Visual Studio Code with the PlatformIO IDE extension installed.

3.  **Upload Filesystem Image**:
    -   The compressed animation file `data/BadAppleBin.bin` is included in the repository.
    -   In the PlatformIO sidebar, under "Project Tasks", select **"Upload Filesystem Image"**. This will upload the `.bin` file to the ESP32's LittleFS partition.

4.  **Build and Upload Firmware**:
    -   Connect your wired ESP32 to your computer.
    -   In PlatformIO, click **"Upload"** to build and flash the main application firmware (`src/main.cpp`) to the ESP32.

The animation should start playing automatically after the device boots.
