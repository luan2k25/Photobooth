import cv2
import numpy as np


class FilterManager:
    @staticmethod
    def grayscale(image):
        return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    @staticmethod
    def sepia(image):
        kernel = np.array([
            [0.272, 0.534, 0.131],
            [0.349, 0.686, 0.168],
            [0.393, 0.769, 0.189]
        ])
        sepia_img = cv2.transform(image, kernel)
        return np.clip(sepia_img, 0, 255).astype(np.uint8)

    @staticmethod
    def vintage(image):
        blur = cv2.GaussianBlur(image, (0, 0), 10)
        return cv2.addWeighted(image, 0.7, blur, 0.3, 0)

    @staticmethod
    def soft_blur(image):
        return cv2.GaussianBlur(image, (7, 7), 0)

    @classmethod
    def apply(cls, image, filter_name):
        if filter_name == "None":
            return image
        if not hasattr(cls, filter_name):
            raise ValueError(f"Filter không tồn tại: {filter_name}")
        return getattr(cls, filter_name)(image)
