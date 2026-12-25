import time
import cv2
import threading
from notify import send_alert
from ultralytics import YOLO
from rules import LeftBehindRule

ITEMS = {"backpack", "handbag", "suitcase", "book", "laptop", "bottle", "cell phone"}

model = YOLO("yolo26n.pt")
cap = cv2.VideoCapture(0)
rule = LeftBehindRule(wait=10)

while True:
    ok, frame = cap.read()
    if not ok:
        print("Could not read from camera")
        break

    result = model(frame, verbose=False)[0]
    seen = {model.names[int(c)] for c in result.boxes.cls}
    view = result.plot()

    if rule.update("person" in seen, bool(seen & ITEMS), time.monotonic()):
        items = ", ".join(seen & ITEMS) or "item"
        photo = f"alert_{int(time.time())}.jpg"
        cv2.imwrite(photo, view)
        print("ALERT:", items)
        threading.Thread(target=send_alert, args=(items, photo)).start()
     
    cv2.imshow("Room monitor - press q to quit", view)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()