import cv2
import numpy as np
import time

#capture and store the bg frame
#detect the red clored cloth using colro detection / detection algorithim
#segment out the red colored cloth by generating a mask used in code
#generate the final augmented output to create a magical effect

video = cv2.VideoCapture(0)
video.set(cv2.CAP_PROP_BUFFERSIZE, 1)
time.sleep(1)

background = 0
count = 0

for i in range(60):
    return_val,background = video.read()
    if not return_val:
        continue

background = np.flip(background, axis=1)

while (video.isOpened()):
    return_val,image = video.read()
    if not return_val:
        break
    count += 1

    image = np.flip(image,axis=1)
    hsv = cv2.cvtColor(image,cv2.COLOR_BGR2HSV)

    lower_red = np.array([100,40,40])
    upper_red = np.array([100,255,255])
    mask1 = cv2.inRange(hsv,lower_red,upper_red)

    lower_red = np.array([155,40,40])
    upper_red = np.array([180,255,255])
    mask2 = cv2.inRange(hsv,lower_red,upper_red)
    mask1 += mask2


    mask1 = cv2.morphologyEx(mask1,cv2.MORPH_OPEN,np.ones((3,3),np.uint8),iterations = 2)
    mask1 = cv2.dilate(mask1,np.ones((3,3),np.uint8),iterations=1)

    mask2 = cv2.bitwise_not(mask1)

    res1 = cv2.bitwise_and(background,background,mask = mask1)
    res2 = cv2.bitwise_and(image,image,mask = mask2)
    output = cv2.addWeighted(res1,1,res2,1,0)
    cv2.imshow("invisible",output)
    k = cv2.waitKey(10)
    if k == 27:
        break

