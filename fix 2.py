import cv2

# تحميل الصورة
image = cv2.imread("thrmal image.jpg")
clone = image.copy()
roi = []

def draw_rectangle(event, x, y, flags, param):
    global roi, clone

    if event == cv2.EVENT_LBUTTONDOWN:
        roi = [(x, y)]  # النقطة الأولى
    elif event == cv2.EVENT_LBUTTONUP:
        roi.append((x, y))  # النقطة الثانية
        cv2.rectangle(clone, roi[0], roi[1], (0, 255, 0), 2)
        cv2.imshow("Image", clone)

        # استخراج الإحداثيات
        x1, y1 = roi[0]
        x2, y2 = roi[1]
        x, y = min(x1, x2), min(y1, y2)
        w, h = abs(x2 - x1), abs(y2 - y1)
        print(f"x = {x}, y = {y}, w = {w}, h = {h}")

cv2.namedWindow("Image")
cv2.setMouseCallback("Image", draw_rectangle)

while True:
    cv2.imshow("Image", clone)
    key = cv2.waitKey(1) & 0xFF
    if key == 27:  # اضغط Esc للخروج
        break

cv2.destroyAllWindows()
