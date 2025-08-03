# ocr_test.py

from google.cloud import vision
import io

def run_ocr(image_path):
    client = vision.ImageAnnotatorClient()

    with io.open(image_path, 'rb') as image_file:
        content = image_file.read()

    image = vision.Image(content=content)
    response = client.text_detection(image=image)

    texts = response.text_annotations
    if not texts:
        print("No text detected.")
        return

    print("Detected text:")
    for text in texts:
        print(text.description)

if __name__ == "__main__":
    run_ocr("test_image.jpg")
