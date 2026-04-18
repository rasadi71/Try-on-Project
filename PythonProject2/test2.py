import os
import cvzone
import cv2
from cvzone.PoseModule import PoseDetector

cap = cv2.VideoCapture(1)
detector = PoseDetector()

shirtFolderPath = "./shirts"
listShirts = os.listdir(shirtFolderPath)

fixedRatio = 546 / 90
shirtRatioHeightWidth = 581 / 440

imageNumber = 0

# Buttons
imgButtonRight = cv2.imread("button.png", cv2.IMREAD_UNCHANGED)
imgButtonLeft = cv2.flip(imgButtonRight, 1)

counterRight = 0
counterLeft = 0
selectionSpeed = 10

# 🔥 Smooth scaling
prevWidth = 200

while True:
    success, img = cap.read()
    img = detector.findPose(img)

    lmList, bboxInfo = detector.findPosition(img, bboxWithHands=False, draw=False)

    if lmList:

        lm11 = lmList[11][1:3]
        lm12 = lmList[12][1:3]

        # 🔥 Distance calculation
        distance = abs(lm11[0] - lm12[0])

        # 🔥 CONDITION: if too far → show warning
        if distance < 50:
            cv2.putText(img, "MOVE CLOSER!", (200, 100),
                        cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 4)
        else:
            # Load shirt
            imgShirt = cv2.imread(
                os.path.join(shirtFolderPath, listShirts[imageNumber]),
                cv2.IMREAD_UNCHANGED
            )

            # 🔥 Stable width
            widthOfShirt = int(distance * fixedRatio)
            widthOfShirt = max(60, widthOfShirt)

            # 🔥 Smooth scaling (reduce shaking)
            widthOfShirt = int(prevWidth * 0.7 + widthOfShirt * 0.3)
            prevWidth = widthOfShirt

            imgShirt = cv2.resize(
                imgShirt,
                (widthOfShirt, int(widthOfShirt * shirtRatioHeightWidth))
            )

            # 🔥 Center positioning (better than lm12)
            centerX = (lm11[0] + lm12[0]) // 2
            centerY = (lm11[1] + lm12[1]) // 2

            offset = int(widthOfShirt * 0.25), int(widthOfShirt * 0.3)

            try:
                img = cvzone.overlayPNG(
                    img,
                    imgShirt,
                    (centerX - offset[0], centerY - offset[1])
                )
            except:
                pass

        # Buttons UI
        img = cvzone.overlayPNG(img, imgButtonRight, (50,50))
        img = cvzone.overlayPNG(img, imgButtonLeft, (50,50))

        # Right hand → next shirt
        if lmList[16][1] < 300:
            counterRight += 1
            cv2.ellipse(img, (1138, 360), (66, 66), 0, 0,
                        counterRight * selectionSpeed, (0, 255, 0), 20)
            if counterRight * selectionSpeed > 360:
                counterRight = 0
                if imageNumber < len(listShirts) - 1:
                    imageNumber += 1

        # Left hand → previous shirt
        elif lmList[15][1] < 300:
            counterLeft += 1
            cv2.ellipse(img, (139, 360), (66, 66), 0, 0,
                        counterLeft * selectionSpeed, (0, 255, 0), 20)
            if counterLeft * selectionSpeed > 360:
                counterLeft = 0
                if imageNumber > 0:
                    imageNumber -= 1

        else:
            counterRight = 0
            counterLeft = 0

    cv2.namedWindow("img", cv2.WND_PROP_FULLSCREEN)
    cv2.setWindowProperty("img", cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)

    cv2.imshow("img", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
