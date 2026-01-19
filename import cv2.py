import cv2
import numpy as np

def stack_images(images, scale=0.5):
    resized = []
    for img in images:
        if len(img.shape) == 2:  # grayscale
            img = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
        img = cv2.resize(img, None, fx=scale, fy=scale)
        resized.append(img)
    return np.hstack(resized)

def main():
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

    if not cap.isOpened():
        print("❌ Could not open webcam")
        return

    mode = 0  # start with original

    print("""
    Controls:
    0 - Original
    1 - Grayscale
    2 - Blur
    3 - Edges
    4 - All views
    q / ESC - Quit
    """)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        blur = cv2.GaussianBlur(gray, (9, 9), 0)
        edges = cv2.Canny(blur, 50, 150)

        if mode == 0:
            display = frame
        elif mode == 1:
            display = gray
        elif mode == 2:
            display = blur
        elif mode == 3:
            display = edges
        elif mode == 4:
            display = stack_images([frame, gray, blur, edges], scale=0.5)

        cv2.imshow("Webcam Modes", display)

        key = cv2.waitKey(1) & 0xFF

        if key in [27, ord('q')]:
            break
        elif key in [ord('0'), ord('1'), ord('2'), ord('3'), ord('4')]:
            mode = int(chr(key))

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()