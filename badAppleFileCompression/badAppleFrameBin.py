import cv2 as cv
import numpy as np

# open video and .bin file
vid = cv.VideoCapture("badAppleFileCompression/bad-apple.mp4")
fbin = open("badAppleFileCompression/BadAppleBin.bin", "ab")

while True:
    ret, frame = vid.read()
    if (ret):
        # converts frame from video into monochrome 32 x 32 frame, each pixel is just 1 byte
        frame = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
        frame = cv.resize(frame, (32, 32))
        check, scaledImage = cv.threshold(frame, 127, 255, cv.THRESH_BINARY)
        # returns 1024 pixel bytes for the frame
        data = scaledImage.tobytes()
        binBytes = b''
        frameStr = ""
        for i in range(len(data)):
            # converts each byte to a 1 or a 0 and puts it into frameStr
            frameByte = data[i] 
            if (frameByte == 255):
                frameStr += "1"
            else:
                frameStr += "0"
            if ((i + 1) % 8 == 0):
                # once it has 8 bits it turns it into an int which converts to 1 byte
                num: np.uint8  = int(frameStr, 2)
                # adds it to total number of bytes for the frame
                binBytes += num.to_bytes(1)
                frameStr = ""
        #in total the 1024 bytes from the frame get packed into just 128 bytes with each byte representing 8 pixels
        fbin.write(binBytes)
    else:
        break

fbin.close()
cv.destroyAllWindows()

