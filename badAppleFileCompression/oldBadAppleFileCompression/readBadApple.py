import cv2 as cv
import numpy as ny
from PIL import Image

f = open("badAppleFileCompression/oldBadAppleFileCompression/FrameData.txt", "r")
fourcc = cv.VideoWriter.fourcc(*'mp4v')
vid = cv.VideoWriter('badAppleFileCompression/oldBadAppleFileCompression/outputBadApple.mp4',fourcc, 30.0,(32, 32),isColor=False)


while True:
    img = f.read(384)
    bytes = b''
    str = ""
    for i in range(len(img)):
        str += img[i]
        if ((i + 1) % 3 == 0):
            num = int(str)
            byte = b''
            for i in range(8):
                bit = (num  >> i) & 1
                byte = bit.to_bytes(1) + byte
            bytes += byte
            str = ""
    if(len(bytes) == 0):
        break
    np_array = ny.frombuffer(bytes, dtype=ny.uint8).reshape((32, 32))
    image = Image.fromarray(np_array * 255)
    imageCv = (ny.array(image)).astype(ny.uint8)
    vid.write(imageCv)
    image.close()


cv.destroyAllWindows()
vid.release()
f.close()

