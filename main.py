import cv2
import numpy as np


cam = cv2.VideoCapture(0)


lower = np.array([100, 50, 50], dtype=np.uint8)
upper = np.array([140, 255, 255], dtype=np.uint8)
while True:
 _, img = cam.read()
 img_b = cv2.GaussianBlur(img,(5,5),3)
 img_hsv = cv2.cvtColor(img_b, cv2.COLOR_BGR2HSV)
 mask = cv2.inRange(img_hsv,lower,upper )

 mask = cv2.GaussianBlur(mask,(3,3),0)

 cont, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
 for cnt in cont:
  if cv2.contourArea(cnt) > 7000:
   print( cv2.contourArea(cnt))

   x,y,w,h = cv2.boundingRect(cnt)
   cv2.rectangle(img, (x,y), (x+w,y+h), (0,255,0), 2)


 cv2.imshow("cam", img)
 if cv2.waitKey(40) & 0xFF == ord("q"):
  break


cam.release()
cv2.destroyAllWindows()


