import cv2

image = cv2.imread("dog.jpeg")
cv2.imshow("dog", image)
cv2.waitKey(0)
cv2.destroyAllWindow()

