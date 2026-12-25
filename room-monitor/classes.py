from ultralytics import YOLO

ITEMS = {"backpack", "handbag", "suitcase", "book", "laptop", "bottle", "cell phone"}

model = YOLO("yolo26n.pt")

for i, name in model.names.items():
    print(i, name, "<-- in ITEMS" if name in ITEMS else "")

print("Not recognised by the model:", ITEMS - set(model.names.values()))