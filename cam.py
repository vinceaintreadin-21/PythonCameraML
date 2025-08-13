# import cv2 as cv
# import numpy as np
# class Camera:
    
#     def camera(self):
#         cam = cv.VideoCapture(0)

#         if not cam.isOpened():
#             print("Error: Could not open camera.")
#             return

#         while True:
#             ret, frame = cam.read()

#             if not ret:
#                 print("Error: Could not read frame.")
#                 break

#             cv.imshow('Camera Feed', frame)

#             if cv.waitKey(1) & 0xFF == ord('q'):
#                 break

#         cam.release()
#         cv.destroyAllWindows()