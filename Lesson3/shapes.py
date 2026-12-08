import cv2
image = cv2.imread("Lesson3/pikachu.jpg")

start_point = (0,0)
end_point = (50,50)



org = (600,600)
font = cv2.FONT_HERSHEY_SIMPLEX
fontsize = 2
fontcolor = (255,255,255)
fontthickness = 20

rect_spos = (100,100)
rect_epos = (300,300)

circle_center = (500,500)
radius = 100

color = (0,255,0)

thickness = 10
rect_thickness = 3

test = cv2.line(image,start_point,end_point,color,thickness)

rectangle = cv2.rectangle(image,rect_spos,rect_epos,color,rect_thickness)

circle = cv2.circle(image,circle_center,radius,color,thickness)

text = cv2.putText(image,"OpenCV",org,font,fontsize,fontcolor,fontthickness,cv2.LINE_AA)

cv2.imshow("test",test)
cv2.imshow("rectangle",rectangle)
cv2.imshow("circle",circle)
cv2.imshow("text",text)
cv2.waitKey(0)
cv2.destroyAllWindows()


