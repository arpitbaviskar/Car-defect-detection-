""""This code only test static images i.e images taken from google images or any other source. It does not test live camera feed or video streams. The purpose of this code is to validate the functionality of the image processing algorithms on a set of predefined static images. Each image will be processed, and the results will be compared against expected outcomes to ensure accuracy and reliability of the implemented model."""
import cv2
from ultralytics import YOLO

model = YOLO("path/to/custom/model")  # load the custom YOLO26n model
image_path = "path/to/test/image.jpg"  # path to the test image

image = cv2.imread(image_path)
results = model.predict(image)  # perform prediction on the test image
cv2.imshow("Prediction Results", results.render())  # display the prediction results
cv2.waitKey(0)
