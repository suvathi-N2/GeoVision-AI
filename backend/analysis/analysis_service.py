
import json
import os

from image_analysis import SatelliteImageAnalyzer
from feature_extraction import FeatureExtractor


class SatelliteAnalysisService:

    def __init__(self, image_path):
        self.image_path = image_path

    def perform_analysis(self):

        if not os.path.exists(self.image_path):
            raise FileNotFoundError("Image file not found")

        analyzer = SatelliteImageAnalyzer(self.image_path)
        extractor = FeatureExtractor(self.image_path)

        analysis_results = analyzer.analyze_image()
        extracted_features = extractor.extract_all_features()

        final_results = {
            "image_path": self.image_path,
            "analysis": analysis_results,
            "features": extracted_features
        }

        return final_results

    def save_results(self, results, output_path):

        output_directory = os.path.dirname(output_path)

        if output_directory:
            os.makedirs(output_directory, exist_ok=True)

        with open(output_path, "w") as file:
            json.dump(results, file, indent=4)

        return output_path
