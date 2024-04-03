import cv2 as cv

cap = cv.VideoCapture(0)

width = int(cap.get(cv.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv.CAP_PROP_FRAME_HEIGHT))

start = int(width / 2)
end = int(height / 2)

while True:

    ret, frame = cap.read()

    cv.circle(frame, center=(start-25, end), radius=14, color=(0, 0, 255), thickness=2)
    cv.circle(frame, center=(start+25, end), radius=14, color=(0, 0, 255), thickness=2)

    cv.imshow('Live', frame)

    if cv.waitKey(5) & 0xFF == ord('q'):
        break

cap.release()
cv.destroyAllWindows()