# old implementation of file compression, here i store the 0's and 1's into a txt file instead of just pure binary. 
# code is pretty much the same besides how it packs the bits. 
import cv2 as cv

vid = cv.VideoCapture("badAppleFileCompression/bad-apple.mp4")

f = open("badAppleFileCompression/oldBadAppleFileCompression/FrameData.txt", "a")

while True:
    ret, frame = vid.read()
    if (ret):
        frame = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
        frame = cv.resize(frame, (32, 32))
        check, scaledImage = cv.threshold(frame, 127, 255, cv.THRESH_BINARY)
        data = scaledImage.tolist()
        for list in data:
            byteStr = ""
            for i in range(len(list)):
                bit = list[i]
                if (bit == 255):
                    bit = 1
                byteStr += str(bit)
                if ((i + 1) % 8 == 0):
                    # converts 8 bits to a 1 byte unsigned int
                    byte = int(byteStr, 2)
                    output = ""
                    compute = byte
                    # if the number is less than 100 add a 0 so it stay 3 digits long
                    if (compute < 100):
                        output += "0"
                    # add a 0 for the same reason
                    if (compute < 10):
                        output += "0"
                    f.write(output + str(byte))
                    byteStr = ""
    else:
        break
cv.destroyAllWindows()
f.close()