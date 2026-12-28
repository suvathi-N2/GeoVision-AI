
import json
import os

from image_understanding import ImageUnderstanding


class UnderstandingService:

    def __init__(self, image_path):
        self.image_path = image_path

    def process_image(self):

        analyzer = ImageUnderstanding(self.image_path)

        results = analyzer.understand_image()

        return {
            "image_path": self.image_path,
            "understanding_results": results
        }

    def save_results(self, results):

        os.makedirs("output", exist_ok=True)

        with open(
            "output/understanding_results.json",
            "w"
        ) as file:

            json.dump(results, file, indent=4)

        return "output/understanding_results.json"
