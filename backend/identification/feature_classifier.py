
import cv2
import numpy as np


class FeatureClassifier:

    def __init__(self, image_path):
        self.image_path = image_path
        self.image = None

    def load_image(self):

        self.image = cv2.imread(self.image_path)

        if self.image is None:
            raise ValueError("Unable to load satellite image")

        return self.image

    def classify_features(self):

        if self.image is None:
            self.load_image()

        hsv = cv2.cvtColor(
            self.image, cv2.COLOR_BGR2HSV
        )

        total_pixels = self.image.shape[0] * self.image.shape[1]

        features = {}

        color_ranges = {
            "vegetation": (
                np.array([25, 30, 30]),
                np.array([95, 255, 255])
            ),

            "water": (
                np.array([85, 40, 30]),
                np.array([140, 255, 255])
            )
        }

        for feature, (lower, upper) in color_ranges.items():

            mask = cv2.inRange(hsv, lower, upper)

            pixel_count = cv2.countNonZero(mask)

            percentage = (pixel_count / total_pixels) * 100

            features[feature] = {
                "pixel_count": pixel_count,
                "percentage": round(percentage, 2)
            }

        return features

    def get_classification_result(self):

        results = self.classify_features()

        return {
            "classification": results,
            "method": "HSV color-based classification"
        }
