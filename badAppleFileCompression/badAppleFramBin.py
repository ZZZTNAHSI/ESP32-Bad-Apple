import cv2 as cv
import numpy as np
vid = cv.VideoCapture("badAppleFileCompression/bad-apple.mp4")

fbin = open("badAppleFileCompression/BadAppleBin.bin", "ab")



lst = ""
frameBytes = b''
checkBytes = b''
while True:
    ret, frame = vid.read()
    if (ret):
        frame = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
        frame = cv.resize(frame, (32, 32))
        check, scaledImage = cv.threshold(frame, 127, 255, cv.THRESH_BINARY)
        data = scaledImage.tobytes()
        binBytes = b''
        frameStr = ""
        for i in range(len(data)):
            frameByte = data[i] 
            if (frameByte == 255):
                frameStr += "1"
            else:
                frameStr += "0"
            if ((i + 1) % 8 == 0):
                num: np.uint8  = int(frameStr, 2)
                binBytes += num.to_bytes(1)
                frameStr = ""

        fbin.write(binBytes)
    else:
        break

fbin.close()
cv.destroyAllWindows()

