import cv2 as cv

cam = cv.VideoCapture(0)

while True:

    ret, frame = cam.read()

    cv.imshow('Camera', frame)

    if cv.waitKey(5) & 0xFF == ord('q'):
        break

cam.release()
cv.destroyAllWindows()