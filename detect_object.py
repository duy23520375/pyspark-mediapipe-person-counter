import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import numpy as np

# Cấu hình model MediaPipe
base_options = python.BaseOptions(model_asset_path='models/efficientdet_lite0.tflite')
options = vision.ObjectDetectorOptions(base_options=base_options, score_threshold=0.5)
detector = vision.ObjectDetector.create_from_options(options)

def detect_person(frame: np.ndarray):
    # Đảm bảo ảnh là hệ màu RGB
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame)
    result = detector.detect(mp_image)
    
    output = []
    if result.detections:
        for detection in result.detections:
            category = detection.categories[0].category_name
            if category == "person":
                bbox = detection.bounding_box
                output.append({
                    "width": bbox.width,
                    "height": bbox.height,
                    "x": bbox.origin_x,
                    "y": bbox.origin_y
                })
    return output