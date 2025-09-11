import cv2
import pytesseract
import re

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

img=cv2.imread("thrmal image.jpg")


x, y, w, h = 228, 103, 85, 26
roi = img[y:y+h, x:x+w]

gray=cv2.cvtColor(roi,cv2.COLOR_BGR2GRAY)
thresh=cv2.threshold(gray,0,255,cv2.THRESH_BINARY_INV+cv2.THRESH_OTSU)[1]

text=pytesseract.image_to_string(thresh,config='--psm 6')
print("text=",text)

#C:\Program Files\Tesseract-OCR