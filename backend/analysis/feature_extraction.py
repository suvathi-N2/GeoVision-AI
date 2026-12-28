
import cv2
import numpy as np


class FeatureExtractor:

    def __init__(self, image_path):
        self.image_path = image_path
        self.image = None

    def load_image(self):

        self.image = cv2.imread(self.image_path)

        if self.image is None:
            raise ValueError("Unable to load satellite image")

        return self.image

    def extract_color_features(self):

        if self.image is None:
            self.load_image()

        mean_color = np.mean(self.image, axis=(0, 1))

        return {
            "blue_mean": round(float(mean_color[0]), 2),
            "green_mean": round(float(mean_color[1]), 2),
            "red_mean": round(float(mean_color[2]), 2)
        }

    def extract_texture_features(self):

        if self.image is None:
            self.load_image()

        gray = cv2.cvtColor(
            self.image, cv2.COLOR_BGR2GRAY
        )

        contrast = float(np.std(gray))
        brightness = float(np.mean(gray))

        return {
            "contrast": round(contrast, 2),
            "brightness": round(brightness, 2)
        }

    def extract_shape_features(self):

        if self.image is None:
            self.load_image()

        gray = cv2.cvtColor(
            self.image, cv2.COLOR_BGR2GRAY
        )

        edges = cv2.Canny(gray, 100, 200)

        contours, _ = cv2.findContours(
            edges,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )

        return {
            "detected_contours": len(contours)
        }

    def extract_all_features(self):

        self.load_image()

        return {
            "color_features": self.extract_color_features(),
            "texture_features": self.extract_texture_features(),
            "shape_features": self.extract_shape_features()
        }
