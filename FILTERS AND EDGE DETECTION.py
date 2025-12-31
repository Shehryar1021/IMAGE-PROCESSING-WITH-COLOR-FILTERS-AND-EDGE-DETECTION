import cv2

img = cv2.imread("photo.jpeg")

while True:
    cv2.imshow("Image", img)
    key = cv2.waitKey(0)

    if key == ord('r'):
        img[:, :, 0] = 0
        img[:, :, 1] = 0

    elif key == ord('g'):
        img[:, :, 0] = 0
        img[:, :, 2] = 0

    elif key == ord('b'):
        img[:, :, 1] = 0
        img[:, :, 2] = 0

    elif key == ord('c'):
        img = cv2.Canny(img, 100, 200)

    elif key == ord('o'):
        img = cv2.imread("photo.jpeg")

    elif key == ord('q'):
        break

cv2.destroyAllWindows()