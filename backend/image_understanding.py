
import cv2
import numpy as np


class ImageUnderstanding:

    def __init__(self, image_path):
        self.image_path = image_path
        self.image = cv2.imread(image_path)

        if self.image is None:
            raise ValueError("Unable to load image")

    def understand_image(self):

        hsv = cv2.cvtColor(
            self.image, cv2.COLOR_BGR2HSV
        )

        total = self.image.shape[0] * self.image.shape[1]

        # Vegetation detection
        green_mask = cv2.inRange(
            hsv,
            np.array([25, 30, 30]),
            np.array([95, 255, 255])
        )

        # Water detection
        blue_mask = cv2.inRange(
            hsv,
            np.array([85, 40, 30]),
            np.array([140, 255, 255])
        )

        green = cv2.countNonZero(green_mask)
        blue = cv2.countNonZero(blue_mask)

        vegetation = (green / total) * 100
        water = (blue / total) * 100

        other = max(0, 100 - vegetation - water)

        if vegetation >= water and vegetation >= other:
            category = "Vegetation Area"
        elif water >= vegetation and water >= other:
            category = "Water Body"
        else:
            category = "Other Land Surface"

        return {
            "land_category": category,
            "vegetation_percentage": round(vegetation, 2),
            "water_percentage": round(water, 2),
            "other_surface_percentage": round(other, 2)
        }
