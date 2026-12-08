import cv2
image = cv2.imread("Lesson3/road.jpg")

l_spos = (0,0)
l_epos = (3000,2000)
l_color = (0,0,255)
l_thickness = 50

h_spos = (0,1000)
h_epos = (3000,1000)
h_color = (0,255,0)
h_thickness = 50

v_spos = (1500,2000)
v_epos = (1500,0)
v_color = (255,0,0)
v_thickness = 50

diagln = cv2.line(image,l_spos,l_epos,l_color,l_thickness)
horiln = cv2.line(image,h_spos,h_epos,h_color,h_thickness)
vertln = cv2.line(image,v_spos,v_epos,v_color,v_thickness)
cv2.imshow("theline",diagln)
cv2.imshow("theline1",horiln)
cv2.imshow("theline2",vertln)
cv2.waitKey(0)
cv2.destroyAllWindows()

