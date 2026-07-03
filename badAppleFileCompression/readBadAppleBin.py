import cv2 as cv
import numpy as ny
from PIL import Image

#initialize video object and open .bin file
fourcc = cv.VideoWriter.fourcc(*'mp4v')
vid = cv.VideoWriter('badAppleFileCompression/outputBadApple.mp4',fourcc, 30.0,(32, 32),isColor=False)
fBin = open("badAppleFileCompression/BadAppleBin.bin", "rb")

while True:
    binBytes = fBin.read(128)

    #when binBytes doesn't read anything leave the while loop
    if (len(binBytes) == 0 or len(binBytes) == -1):
        break

    newBinBytes = b''
    #loop through each individual byte
    for i in range(len(binBytes)):
        binByte = binBytes[i]
        binInt = binByte
        byte = b''
        for x in range(8):
            #each byte contains 8 bits, those 8 bits need to be converted to 8 bytes for opencv to recreate the frame
            bit = ((binInt >> x) & 1)
            #add them in reverse because we're getting the right most bit first
            byte = bit.to_bytes(1) + byte
        newBinBytes += byte
    # convert bytes to pillow image to opencv image and then write to video capture. 
    np_arrayBin = ny.frombuffer(newBinBytes, dtype=ny.uint8).reshape((32, 32))
    binImage = Image.fromarray(np_arrayBin * 255) # times 255 for pure white
    binImageCv = (ny.array(binImage)).astype(ny.uint8)
    vid.write(binImageCv)

vid.release()
fBin.close()
cv.destroyAllWindows()

