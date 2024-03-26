import cv2

img = cv2.imread("\image-01.jpg")

while True:

    cv2.imshow("Image", img)
    
    # statement below means if waited 0ms and Q button pressed then break
    if cv2.waitKey(0) & 0xFF == ord('q'):
        break

cv2.DistroyAllWindows()