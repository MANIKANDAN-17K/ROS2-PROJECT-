!pip install ultralytics
from ultralytics import YOLO
model = YOLO("yolov8n.pt")
results = model("https://www.freepik.com/free-vector/sticker-set-mixed-daily-objects_27284784.htm#fromView=image_search_similar&page=1&position=0&uuid=41b81a00-c2a1-4137-a7d6-d6b1c0fdd0f6&query=Different+things")
results[0].show()
