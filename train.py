import cv2 
from ultralytics import YOLO


def main ():
    model = ultralytics.YOLO("yolo26n.pt"),  # load a pretrained YOLO26n model
    result = model.train(
        data = r"E:\soham_car\Dataset\data.yaml",  # path to dataset.yaml file
        epochs = 25,
        resume = False,
        batch = 16,
        workers = 4,
        flip = True,
        imgsz = 640,
        device = 0

    )

if __name__ == "__main__":
    main()