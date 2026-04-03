import cv2
import numpy as np

def get_color(hsv):

    h,s,v = hsv

    if v > 200 and s < 50:
        return "W"
    elif h < 10 or h > 170:
        return "R"
    elif 10 < h < 25:
        return "O"
    elif 25 < h < 35:
        return "Y"
    elif 35 < h < 85:
        return "G"
    elif 85 < h < 130:
        return "B"

    return "W"


def scan_face():

    cap = cv2.VideoCapture(0)

    while True:

        ret, frame = cap.read()

        frame = cv2.flip(frame,1)

        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

        h, w, _ = frame.shape

        size = 200
        start_x = w//2 - size//2
        start_y = h//2 - size//2

        step = size // 3

        colors = []

        for i in range(3):
            for j in range(3):

                x = start_x + j*step + step//2
                y = start_y + i*step + step//2

                pixel = hsv[y, x]
                color = get_color(pixel)

                colors.append(color)

                cv2.circle(frame, (x,y), 5, (0,255,0), -1)

        cv2.rectangle(frame, (start_x,start_y), (start_x+size,start_y+size), (255,0,0), 2)

        cv2.imshow("Scan Face - Press SPACE", frame)

        key = cv2.waitKey(1)

        if key == 32:
            cap.release()
            cv2.destroyAllWindows()
            return colors

        if key == 27:
            break

    cap.release()
    cv2.destroyAllWindows()


def scan_cube():

    faces = ["U","R","F","D","L","B"]

    cube_data = {}

    for face in faces:

        print(f"Show face: {face}")
        input("Press ENTER to scan...")

        colors = scan_face()

        cube_data[face] = colors

    return cube_data