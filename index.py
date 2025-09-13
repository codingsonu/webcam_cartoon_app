import cv2

def cartoonify(img):
    # resize
    img = cv2.resize(img, (600, 300))
    # convert to gray
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.medianBlur(gray, 5)
    # detect edges
    edges = cv2.adaptiveThreshold(
        gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C,
        cv2.THRESH_BINARY, 9, 9
    )
    # apply cartoon effect
    color = cv2.bilateralFilter(img, 9, 250, 250)
    cartoon = cv2.bitwise_and(color, color, mask=edges)
    return img, cartoon

def capture_and_cartoonify(save_path="cartoon_output.jpg"):
    cap = cv2.VideoCapture(0)  # 0 matlab default webcam, agar 1 ho sakta hai agar dusri camera hai

    if not cap.isOpened():
        print("Webcam open nahi ho paayi")
        return

    print("Webcam open. Press 'c' to capture, 'q' to quit.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Frame nahi mili")
            break

        # show realtime frame
        cv2.imshow("Webcam Live", frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord('c'):  # agar user 'c' dabaye toh capture karega
            original, cartoon = cartoonify(frame)
            # show the cartoonified
            cv2.imshow("Cartoonified", cartoon)
            # save
            cv2.imwrite(save_path, cartoon)
            print(f"Cartoon image saved at {save_path}")
        elif key == ord('q'):  # 'q' dabake exit
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    capture_and_cartoonify("my_cartoon.jpg")
