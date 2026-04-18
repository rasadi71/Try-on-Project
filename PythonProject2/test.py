import cv2
import numpy as np
from scipy.spatial import distance as dist

# Load your image
image = cv2.imread('./shirts/1.png')  # replace with your file
clone = image.copy()

# Mouse callback to select two points
points = []


def click_event(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        points.append((x, y))
        cv2.circle(clone, (x, y), 5, (0, 255, 0), -1)
        cv2.imshow("Select Points", clone)

        if len(points) == 2:
            # Calculate pixel length
            pixel_length = dist.euclidean(points[0], points[1])
            print(f"Measured length in pixels: {pixel_length:.2f}")

            # Draw the line
            cv2.line(clone, points[0], points[1], (255, 0, 0), 2)
            cv2.putText(clone, f"{pixel_length:.1f} px",
                        ((points[0][0] + points[1][0]) // 2, (points[0][1] + points[1][1]) // 2 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
            cv2.imshow("Select Points", clone)


# Show image and let you click two points
cv2.imshow("Select Points", clone)
cv2.setMouseCallback("Select Points", click_event)
cv2.waitKey(0)
cv2.destroyAllWindows()