

# import cv2
# import pickle
# import numpy as np

# # ================= VIDEO =================
# cap = cv2.VideoCapture('carPark.mp4')

# with open('CarParkPos', 'rb') as f:
#     posList = pickle.load(f)

# width, height = 107, 48


# # ================= CHECK PARKING =================
# def checkParkingSpace(imgPro, img):

#     spaceCounter = 0

#     for pos in posList:
#         x, y = pos

#         imgCrop = imgPro[y:y + height, x:x + width]
#         count = cv2.countNonZero(imgCrop)

#         # ✅ Dynamic threshold (auto adjusts better)
#         if count < (width * height) * 0.18:
#             color = (0, 255, 0)   # FREE
#             thickness = 4
#             spaceCounter += 1
#         else:
#             color = (0, 0, 255)   # OCCUPIED
#             thickness = 2

#         cv2.rectangle(img, pos, (x + width, y + height), color, thickness)

#     # ================= SMALL TOP RIGHT TITLE =================

#     total = len(posList)
#     vacant = spaceCounter
#     occupied = total - vacant
#     availability = int((vacant / total) * 100)

#     font = cv2.FONT_HERSHEY_PLAIN   # ⭐ Sharper than DUPLEX
#     fs = 1.2                      # perfect small UI
#     th = 1

#     lines = [
#         ("Total Slots : {}".format(total), (255,255,255)),
#         ("Vacant Slots : {}".format(vacant), (0,255,0)),
#         ("Occupied Slots : {}".format(occupied), (0,0,255)),
#         ("Availability : {} %".format(availability), (255,255,0))
#     ]

#     # -------- AUTO SIZE BACKGROUND --------
#     padding = 6
#     line_height = 18

#     max_width = 0
#     for text, _ in lines:
#         (w_text, h_text), _ = cv2.getTextSize(text, font, fs, th)
#         max_width = max(max_width, w_text)

#     box_w = max_width + padding*2 + 40
#     box_h = line_height * len(lines) + padding*2

#     h, w, _ = img.shape

#     # ⭐ Stick to extreme corner
#     x1 = w - box_w - 3
#     y1 = 1

#     # overlay = img.copy()
#     cv2.rectangle(img, (x1, y1), (x1+box_w, y1+box_h), (0,0,0), -1)

#     # darker = more premium look
#     cv2.addWeighted(img, 0.8, img, 0.2, 0, img)

#     # -------- DRAW TEXT --------
#     y_text = y1 + padding + 10

#     for text, color in lines:
#         cv2.putText(img, text,
#                     (x1 + padding, y_text),
#                     font, fs, color, th, cv2.LINE_AA)
#         y_text += line_height


# # ================= LOOP =================
# while True:

#     # Restart video automatically
#     if cap.get(cv2.CAP_PROP_POS_FRAMES) == cap.get(cv2.CAP_PROP_FRAME_COUNT):
#         cap.set(cv2.CAP_PROP_POS_FRAMES, 0)

#     success, img = cap.read()

#     if not success:
#         break

#     # ================= IMAGE PROCESSING =================
#     imgGray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

#     imgBlur = cv2.GaussianBlur(imgGray, (3, 3), 1)

#     imgThreshold = cv2.adaptiveThreshold(
#         imgBlur,
#         255,
#         cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
#         cv2.THRESH_BINARY_INV,
#         25,
#         16
#     )

#     imgMedian = cv2.medianBlur(imgThreshold, 5)

#     kernel = np.ones((3, 3), np.uint8)
#     imgDilate = cv2.dilate(imgMedian, kernel, iterations=1)

#     # ================= CHECK SPACES =================
#     checkParkingSpace(imgDilate, img)

#     cv2.imshow("Smart Parking AI", img)

#     # Press Q to exit
#     if cv2.waitKey(10) & 0xFF == ord('q'):
#         break


# cap.release()
# cv2.destroyAllWindows()


import cv2
import pickle
import numpy as np

# ================= VIDEO =================
cap = cv2.VideoCapture('carPark.mp4')

with open('CarParkPos', 'rb') as f:
    posList = pickle.load(f)

width, height = 107, 48

# ⭐ Save processed video (optional)
save_video = True
out = None

# ================= CHECK PARKING =================
def checkParkingSpace(imgPro, img):

    spaceCounter = 0

    for pos in posList:
        x, y = pos

        imgCrop = imgPro[y:y + height, x:x + width]
        count = cv2.countNonZero(imgCrop)

        # Dynamic threshold
        if count < (width * height) * 0.18:
            color = (0, 255, 0)   # FREE
            thickness = 4
            spaceCounter += 1
        else:
            color = (0, 0, 255)   # OCCUPIED
            thickness = 2

        cv2.rectangle(img, pos, (x + width, y + height), color, thickness)

    # ================= SUMMARY =================
    total = len(posList)
    vacant = spaceCounter
    occupied = total - vacant
    availability = int((vacant / total) * 100)

    font = cv2.FONT_HERSHEY_PLAIN
    fs = 1.2
    th = 1

    lines = [
        ("Total Slots : {}".format(total), (255,255,255)),
        ("Vacant Slots : {}".format(vacant), (0,255,0)),
        ("Occupied Slots : {}".format(occupied), (0,0,255)),
        ("Availability : {} %".format(availability), (255,255,0))
    ]

    # -------- AUTO SIZE BACKGROUND --------
    padding = 6
    line_height = 18

    max_width = 0
    for text, _ in lines:
        (w_text, h_text), _ = cv2.getTextSize(text, font, fs, th)
        max_width = max(max_width, w_text)

    box_w = max_width + padding*2 + 40
    box_h = line_height * len(lines) + padding*2

    h, w, _ = img.shape

    # ⭐ Stick to extreme top-right corner
    x1 = w - box_w - 3
    y1 = 2

    cv2.rectangle(img, (x1, y1), (x1+box_w, y1+box_h), (0,0,0), -1)
    cv2.addWeighted(img, 0.8, img, 0.2, 0, img)

    # -------- DRAW TEXT --------
    y_text = y1 + padding + 10

    for text, color in lines:
        cv2.putText(img, text,
                    (x1 + padding, y_text),
                    font, fs, color, th, cv2.LINE_AA)
        y_text += line_height

    return img, total, vacant, occupied, availability


# ================= LOOP =================
last_frame = None
frame_size_set = False

while True:
    success, img = cap.read()

    if not success:
        break

    # Initialize video writer once
    if save_video and not frame_size_set:
        h, w, _ = img.shape
        out = cv2.VideoWriter(
            "processed_parking.mp4",
            cv2.VideoWriter_fourcc(*'mp4v'),
            20,
            (w, h)
        )
        frame_size_set = True

    # ================= IMAGE PROCESSING =================
    imgGray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    imgBlur = cv2.GaussianBlur(imgGray, (3, 3), 1)
    imgThreshold = cv2.adaptiveThreshold(
        imgBlur, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY_INV, 25, 16
    )
    imgMedian = cv2.medianBlur(imgThreshold, 5)
    kernel = np.ones((3, 3), np.uint8)
    imgDilate = cv2.dilate(imgMedian, kernel, iterations=1)

    # ================= CHECK SPACES =================
    img, total, vacant, occupied, availability = checkParkingSpace(imgDilate, img)

    last_frame = img.copy()

    # Save video frame
    if save_video:
        out.write(img)

    cv2.imshow("Smart Parking AI", img)

    # Press Q to exit early
    if cv2.waitKey(10) & 0xFF == ord('q'):
        break

# ================= SAVE FINAL OUTPUT =================
if last_frame is not None:
    cv2.imwrite("final_parking_result.jpg", last_frame)
    print("✅ Final frame saved as final_parking_result.jpg")

    # Save summary text
    with open("parking_summary.txt", "w") as f:
        f.write(f"Total Slots: {total}\n")
        f.write(f"Vacant Slots: {vacant}\n")
        f.write(f"Occupied Slots: {occupied}\n")
        f.write(f"Availability: {availability}%\n")

    print("✅ Summary saved as parking_summary.txt")

# Release resources
cap.release()
if save_video and out is not None:
    out.release()

cv2.destroyAllWindows()
