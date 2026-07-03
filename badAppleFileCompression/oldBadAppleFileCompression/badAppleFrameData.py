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
                    byte = int(byteStr, 2)
                    output = ""
                    compute = byte
                    if (compute < 100):
                        output += "0"
                    if (compute < 10):
                        output += "0"
                    f.write(output + str(byte))
                    byteStr = ""
    else:
        break
cv.destroyAllWindows()
f.close()