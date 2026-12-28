
import cv2
import numpy as np
import os


class SatelliteImageAnalyzer:

    def __init__(self, image_path):
        self.image_path = image_path
        self.image = None

    def load_image(self):
        if not os.path.exists(self.image_path):
            raise FileNotFoundError("Satellite image not found")

        self.image = cv2.imread(self.image_path)

        if self.image is None:
            raise ValueError("Unable to read the image")

        return self.image

    def get_image_information(self):

        if self.image is None:
            self.load_image()

        height, width, channels = self.image.shape

        return {
            "image_width": width,
            "image_height": height,
            "channels": channels,
            "image_size": f"{width}x{height}"
        }

    def analyze_vegetation(self):

        if self.image is None:
            self.load_image()

        hsv = cv2.cvtColor(self.image, cv2.COLOR_BGR2HSV)

        lower_green = np.array([25, 30, 30])
        upper_green = np.array([95, 255, 255])

        vegetation_mask = cv2.inRange(
            hsv, lower_green, upper_green
        )

        total_pixels = self.image.shape[0] * self.image.shape[1]
        vegetation_pixels = cv2.countNonZero(vegetation_mask)

        percentage = (vegetation_pixels / total_pixels) * 100

        return round(percentage, 2)

    def analyze_water(self):

        if self.image is None:
            self.load_image()

        hsv = cv2.cvtColor(self.image, cv2.COLOR_BGR2HSV)

        lower_blue = np.array([85, 40, 30])
        upper_blue = np.array([140, 255, 255])

        water_mask = cv2.inRange(
            hsv, lower_blue, upper_blue
        )

        total_pixels = self.image.shape[0] * self.image.shape[1]
        water_pixels = cv2.countNonZero(water_mask)

        percentage = (water_pixels / total_pixels) * 100

        return round(percentage, 2)

    def analyze_edges(self):

        if self.image is None:
            self.load_image()

        gray = cv2.cvtColor(self.image, cv2.COLOR_BGR2GRAY)

        edges = cv2.Canny(gray, 100, 200)

        edge_pixels = cv2.countNonZero(edges)

        return edge_pixels

    def analyze_image(self):

        self.load_image()

        results = {
            "image_information": self.get_image_information(),
            "vegetation_percentage": self.analyze_vegetation(),
            "water_percentage": self.analyze_water(),
            "edge_pixel_count": self.analyze_edges()
        }

        return results
