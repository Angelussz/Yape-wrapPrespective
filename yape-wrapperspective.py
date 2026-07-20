import cv2

import numpy as np

def biggest_contour(contours):
    biggest = np.array([])
    max_area = 0
    for i in contours:
        area = cv2.contourArea(i)
        if area > 1000:
            
            peri = cv2.arcLength(i, True)
            approx = cv2.approxPolyDP(i, 0.05 * peri, True)
            print("aprox: ", approx)
            if area > max_area and 4 <= len(approx) <= 8:
                biggest = approx
                max_area = area
    return biggest

img = cv2.imread('input_yape/photo_01.jpg')
img_original = img.copy()

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
gray = cv2.bilateralFilter(gray, 20, 30, 30)
# edged = cv2.Canny(gray, 10, 20)
edged = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV, 51, 11)
kernel = np.ones((9, 9), np.uint8)

edged = cv2.morphologyEx(edged, cv2.MORPH_CLOSE, kernel)
contours, hierarchy = cv2.findContours(edged.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
contours = sorted(contours, key=cv2.contourArea, reverse=True)[:10]

biggest = biggest_contour(contours)
print("biggest:\n ",biggest)
if len(biggest) >= 4:
    cv2.drawContours(img, [biggest], -1, (0, 255, 0), 3)

    points = biggest.reshape(-1, 2)
    input_points = np.zeros((4, 2), dtype="float32")

    points_sum = points.sum(axis=1)
    input_points[0] = points[np.argmin(points_sum)]
    input_points[3] = points[np.argmax(points_sum)]

    points_diff = np.diff(points, axis=1)
    input_points[1] = points[np.argmin(points_diff)]
    input_points[2] = points[np.argmax(points_diff)]

    (top_left, top_right, bottom_right, bottom_left) = input_points
    bottom_width = np.sqrt(((bottom_right[0] - bottom_left[0]) ** 2) + ((bottom_right[1] - bottom_left[1]) ** 2))
    top_width = np.sqrt(((top_right[0] - top_left[0]) ** 2) + ((top_right[1] - top_left[1]) ** 2))
    right_height = np.sqrt(((top_right[0] - bottom_right[0]) ** 2) + ((top_right[1] - bottom_right[1]) ** 2))
    left_height = np.sqrt(((top_left[0] - bottom_left[0]) ** 2) + ((top_left[1] - bottom_left[1]) ** 2))

    max_width = max(int(bottom_width), int(top_width))
    max_height = int(max_width * 1.414)  # for A4

    converted_points = np.float32([[0, 0], [max_width, 0], [0, max_height], [max_width, max_height]])

    matrix = cv2.getPerspectiveTransform(input_points, converted_points)
    img_output = cv2.warpPerspective(img_original, matrix, (max_width, max_height))
    
    cv2.namedWindow("Warped perspective", cv2.WINDOW_NORMAL)
    cv2.imshow("Warped perspective", img_output)
else:
    print("⚠️ No se detectó un contorno válido de 4 esquinas. ¡Prueba subiendo el multiplicador de peri!")
all_countours = img_original.copy()
cv2.drawContours(all_countours, contours, -1, (255, 0, 0), 2)

gray = np.stack((gray,)*3, axis= -1)
edged = np.stack((edged,)*3, axis= -1)

img_hor = np.hstack((img_original, gray, edged, img,all_countours))

cv2.namedWindow("Contour detection", cv2.WINDOW_NORMAL)
cv2.imshow("Contour detection", img_hor)    
# cv2.namedWindow("Warped perspective", cv2.WINDOW_NORMAL)
# cv2.imshow("Warped perspective", img_output)
# cv2.imshow('Original', img)
# cv2.imshow('Gray', gray)
# cv2.imshow('Edges',edged)



cv2.waitKey(0)
