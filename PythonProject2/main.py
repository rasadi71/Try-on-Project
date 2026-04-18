import cv2
import cvzone
from cvzone.PoseModule import PoseDetector
import os

from test import widthOfShirt

cap = cv2.VideoCapture(1)

detector = PoseDetector()

listShirts = os.listdir("./shirts/")
print(listShirts)

fixratio = 262/190

while True:
    success, img = cap.read()
    if not success:
        break

    img = detector.findPose(img)

    lmlist , bbxInfo = detector.findPosition(img, bboxWithHands=False , draw=False)


    if bbxInfo :

       lm11=lmlist[11][1:3]
       lm12 = lmlist[12][1:3]
       print(lmlist)
       imgShirt = cv2.imread(os.path.join("./shirts/", listShirts[1]),cv2.IMREAD_UNCHANGED)

       imgShirt =cv2.resize(imgShirt,None, fx=2, fy=2)

       widthOfShirt =int((lm12[0] - lm11[0])*fixratio)

       print(widthOfShirt)



       try:
           img = cvzone.overlayPNG(img, imgShirt, lm12)
       except:
           pass

    cv2.namedWindow("img", cv2.WND_PROP_FULLSCREEN)
    cv2.setWindowProperty("img", cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)

    cv2.imshow("img", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
