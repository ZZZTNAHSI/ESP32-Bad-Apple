import cv2 as cv
import numpy as ny
from PIL import Image
fourcc = cv.VideoWriter.fourcc(*'mp4v')
vid = cv.VideoWriter('badAppleFileCompression/outputBadApple.mp4',fourcc, 30.0,(32, 32),isColor=False)
fBin = open("badAppleFileCompression/BadAppleBin.bin", "rb")
while True:

    binBytes = fBin.read(128)
    if (len(binBytes) == 0 or len(binBytes) == -1):
        break
    newBinBytes = b''
    for i in range(len(binBytes)):
        binByte = binBytes[i]
        binInt = binByte
        byte = b''
        for x in range(8):
            bit = ((binInt >> x) & 1)
            byte = bit.to_bytes(1) + byte
        newBinBytes += byte
    np_arrayBin = ny.frombuffer(newBinBytes, dtype=ny.uint8).reshape((32, 32))
    binImage = Image.fromarray(np_arrayBin * 255)
    binImageCv = (ny.array(binImage)).astype(ny.uint8)
    vid.write(binImageCv)


vid.release()
fBin.close()
cv.destroyAllWindows()

