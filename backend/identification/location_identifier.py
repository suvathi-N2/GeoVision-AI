import cv2


class LocationIdentifier:

    def __init__(self, image_path):
        self.image_path = image_path
        self.image = None

    def load_image(self):

        self.image = cv2.imread(self.image_path)

        if self.image is None:
            raise ValueError("Unable to load satellite image")

        return self.image

    def get_image_location_details(self):

        if self.image is None:
            self.load_image()

        height, width = self.image.shape[:2]

        return {
            "image_width": width,
            "image_height": height,
            "image_center": {
                "x": width // 2,
                "y": height // 2
            },
            "coordinate_system": "Image pixel coordinates"
        }

    def identify_regions(self):

        if self.image is None:
            self.load_image()

        height, width = self.image.shape[:2]

        regions = {
            "top_left": [0, 0, width // 2, height // 2],
            "top_right": [width // 2, 0, width, height // 2],
            "bottom_left": [0, height // 2, width // 2, height],
            "bottom_right": [
                width // 2,
                height // 2,
                width,
                height
            ]
        }

        return regions