import cv2 as cv

# img = cv.imread('Red and Beige Minimalist Lines General Organization Chart (1).png', cv.IMREAD_UNCHANGED)

# cv.imshow('Image', img)
# cv.waitKey(0)

cam = cv.VideoCapture(0)

if not cam.isOpened():
    print("Error: Could not open camera.")
    
while True:
    ret, frame = cam.read()
    
    if not ret:
        print("Error: Could not read frame.")
        break
    
    cv.imshow('Camera Feed', frame)
    
    if cv.waitKey(1) & 0xFF == ord('q'):
        break
    
cam.release()
cv.destroyAllWindows()