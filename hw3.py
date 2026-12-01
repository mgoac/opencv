import cv2
import numpy as np

img = cv2.imread("image.jpg")

for size in [3, 5, 7]:
    kernel = np.ones((size, size), np.uint8)
    eroded = cv2.erode(img, kernel, iterations=1)

    cv2.imshow(f"Erosion ({size},{size})", eroded)

cv2.imshow("Original", img)

cv2.waitKey(0)
cv2.destroyAllWindows()