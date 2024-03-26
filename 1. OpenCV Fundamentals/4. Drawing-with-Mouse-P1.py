import cv2
import numpy as np

# defining function that draws
def draw_circle(event, x, y, flags, param):
    '''
    event : right click or left click happened
    x and y are mouse positions
    '''
    if event == cv2.EVENT_LBUTTONDOWN: #it means if Left button has been clicked
        cv2.circle(img, (x, y), 10, (0, 0, 255), -1)
    elif event == cv2.EVENT_RBUTTONDOWN:
        cv2.circle(img, (x, y), 10, (255, 0, 0), -1)

# connecting function to our image and also connecting mouse
cv2.namedWindow(winname="WhiteBoard")
cv2.setMouseCallback("WhiteBoard", draw_circle)

# creating our image and window
img = np.ones((1024, 1024, 3))

while True:

    cv2.imshow("WhiteBoard", img)

    if cv2.waitKey(20) & 0xFF == ord('q'):
        break

cv2.destroyAllWindows()