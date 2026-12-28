from .object_detector import ObjectDetector
from .feature_classifier import FeatureClassifier
from .location_identifier import LocationIdentifier


class IdentificationService:

    def __init__(self, image_path):
        self.image_path = image_path

        self.object_detector = ObjectDetector(image_path)
        self.feature_classifier = FeatureClassifier(image_path)
        self.location_identifier = LocationIdentifier(image_path)

    def identify_image_features(self):

        object_results = self.object_detector.detect_objects()

        classification_results = (
            self.feature_classifier.get_classification_result()
        )

        location_results = (
            self.location_identifier.get_image_location_details()
        )

        region_results = (
            self.location_identifier.identify_regions()
        )

        return {
            "objects": object_results,
            "features": classification_results,
            "location_details": location_results,
            "image_regions": region_results
        }