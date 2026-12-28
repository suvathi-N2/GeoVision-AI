
import cv2
import numpy as np


class ObjectDetector:

    def __init__(self, image_path):
        self.image_path = image_path
        self.image = None

    def load_image(self):

        self.image = cv2.imread(self.image_path)

        if self.image is None:
            raise ValueError("Unable to load satellite image")

        return self.image

    def detect_buildings(self):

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

        building_candidates = []

        for contour in contours:

            area = cv2.contourArea(contour)

            if area > 100:

                x, y, w, h = cv2.boundingRect(contour)

                aspect_ratio = w / float(h)

                if 0.5 <= aspect_ratio <= 2.0:

                    building_candidates.append({
                        "x": x,
                        "y": y,
                        "width": w,
                        "height": h,
                        "area": round(area, 2)
                    })

        return building_candidates

    def detect_roads(self):

        if self.image is None:
            self.load_image()

        gray = cv2.cvtColor(
            self.image, cv2.COLOR_BGR2GRAY
        )

        edges = cv2.Canny(gray, 50, 150)

        lines = cv2.HoughLinesP(
            edges,
            1,
            np.pi / 180,
            threshold=50,
            minLineLength=30,
            maxLineGap=10
        )

        road_candidates = []

        if lines is not None:

            for line in lines:

                x1, y1, x2, y2 = line[0]

                road_candidates.append({
                    "start": [int(x1), int(y1)],
                    "end": [int(x2), int(y2)]
                })

        return road_candidates

    def detect_objects(self):

        self.load_image()

        return {
            "building_candidates": self.detect_buildings(),
            "road_candidates": self.detect_roads()
        }
