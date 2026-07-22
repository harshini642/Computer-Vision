import cv2
image=cv2.imread("download.png")
gray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
resize=cv2.resize(image,(200,200))
cv2.imshow("Orginal image",image)
cv2.imshow("Grayscale",gray)
cv2.imshow("Resized image",resize)
cv2.waitKey(0)
cv2.destroyAllWindows()