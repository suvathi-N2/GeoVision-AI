
from understanding_service import UnderstandingService


image_path = input("Enter satellite image path: ")

try:

    service = UnderstandingService(image_path)

    results = service.process_image()

    print("\nGEO VISION AI")
    print("IMAGE UNDERSTANDING RESULTS")

    print(results)

    saved_file = service.save_results(results)

    print("\nAnalysis completed successfully!")
    print("Saved file:", saved_file)

except Exception as error:

    print("Error:", error)
