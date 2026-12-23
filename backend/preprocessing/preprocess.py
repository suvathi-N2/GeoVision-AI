
import cv2
import os


# Image Preprocessing Function
def preprocess_image(input_path, output_path=None, width=256, height=256):

    # Check whether image file exists
    if not os.path.exists(input_path):
        print("Error: Image file not found!")
        return None

    # Read the satellite image
    image = cv2.imread(input_path)

    if image is None:
        print("Error: Unable to read image!")
        return None

    # Resize the image
    resized_image = cv2.resize(image, (width, height))

    # Convert BGR image to RGB
    rgb_image = cv2.cvtColor(resized_image, cv2.COLOR_BGR2RGB)

    # Create output folder
    if output_path is None:
        output_folder = os.path.join(
            os.path.dirname(__file__), "processed"
        )
        os.makedirs(output_folder, exist_ok=True)

        filename = os.path.basename(input_path)
        output_path = os.path.join(
            output_folder, "processed_" + filename
        )
    else:
        os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)

    # Convert RGB back to BGR for saving with OpenCV
    save_image = cv2.cvtColor(rgb_image, cv2.COLOR_RGB2BGR)

    # Save processed image
    success = cv2.imwrite(output_path, save_image)

    if not success:
        print("Error: Unable to save processed image!")
        return None

    print("Image preprocessing completed successfully!")
    print("Image size: 256 x 256")
    print("Saved location:", output_path)

    return rgb_image


if __name__ == "__main__":

    input_image = os.path.join(
        os.path.dirname(__file__),
        "uploads",
        "Screenshot_2026-12-23_102937.png"
    )

    preprocess_image(input_image)
