import numpy as np
import cv2

# means if mouse button is down be True, and if up be False
drawing = False #default is going to be False because mouse button hasnt been pressed yet
ix, iy = -1, -1

def draw_rectangle(event, x, y, flags, param):
    
    global drawing, ix, iy

    if event == cv2.EVENT_LBUTTONDOWN:
        drawing = True # if left button has been clicked, now it means drawing has been started
        ix, iy = x, y # update location of mouse to global variables
    elif event == cv2.EVENT_MOUSEMOVE:
        if drawing == True:
            cv2.rectangle(img, 
                          (ix, iy), #the point we pressed the button is the start point 
                          (x, y), # the point mouse is currently located is end point
                          (0, 0, 255), 
                          -1)
    elif event == cv2.EVENT_LBUTTONUP: # when we have released the button
        drawing = False
        cv2.rectangle(img, (ix, iy), (x, y), (0, 0, 255), -1)

cv2.namedWindow(winname="WhiteBoard")
cv2.setMouseCallback("WhiteBoard", draw_rectangle)

img = np.ones((1024, 1024, 3))

while True:

    cv2.imshow("WhiteBoard", img)
    if cv2.waitKey(5) & 0xFF == ord('q'):
        break

cv2.destroyAllWindows()