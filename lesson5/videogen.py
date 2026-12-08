import cv2
import os
from PIL import Image
path = "/home/mgoal/Desktop/Coding/VScode/opencv/lesson5/photos"
os.chdir(path)

meanwidth = 0
meanheight = 0

num_of_images = len(os.listdir('.'))

for file in os.listdir('.'):
    if file.endswith('.jpg') or file.endswith('.jpeg') or file.endswith('.png'):
        img=Image.open(os.path.join(path,file))
        width,height = img.size
        meanwidth += width
        meanheight += height

meanwidth /= num_of_images
meanheight /= num_of_images


for file in os.listdir('.'):
    if file.endswith('.jpg') or file.endswith('.jpeg') or file.endswith('.png'):
        img=Image.open(os.path.join(path,file))
        image_resized = img.resize((meanwidth,meanheight))
        image_resized.save(file,'JPEG',quality=100)
        print("Done")

def video_gen():
    video_name = "final.avi"
    os.chdir(path)
    image_list = []
    for image in os.listdir('.'):
        image_list.append(image)

    frame = cv2.imread(os.path.join(".",image_list[0]))
    height,width,layer = frame.shape
    #cv2.VideoWriter(filename,fourcc,fps,frameSize)
    video = cv2.VideoWriter(video_name,0,1,(width,height))
    for image in image_list:
        video.write(cv2.imread(os.path.join(".",image)))
    cv2.destroyAllWindows()
    video.release()

video_gen()



