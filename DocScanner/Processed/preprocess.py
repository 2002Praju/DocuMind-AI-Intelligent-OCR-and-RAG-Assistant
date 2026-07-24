import easyocr
from pathlib import Path
import os
import cv2

# Define folder name
INPUT_FOLDER = "E:\RESUME_PROJECTS\DocuMind-AI-Intelligent-OCR-and-RAG-Assistant\DocScanner\DataSource\Data"
OUTPUT_FOLDER = "ProcessedData/"
reader = easyocr.Reader(['en'])

# Supported image extensions
VALID_EXTENSIONS = ('.jpg', '.jpeg', '.png', '.bmp','.tiff', '.webp')

# Loop through all files in the input folder
for filename in os.listdir(INPUT_FOLDER):
    if filename.lower().endswith(VALID_EXTENSIONS):
        image_path = os.path.join(INPUT_FOLDER, filename)
        print(f"Processing: {filename}...")
        try:
            # Load the image using OpenCV
            image = cv2.imread(image_path)
            
            if image is None:
                print(f"Skipping {filename}: Could not read image.")
                continue

            # Perform OCR to extract text
            extracted_text = reader.readtext(image)

            # Create a corresponding text file name
            base_name = os.path.splitext(filename)[0]
            txt_filename = f"{base_name}.txt"
            txt_path = os.path.join(OUTPUT_FOLDER, txt_filename)

            # Save the extracted text into the processed folder
            with open(txt_path, "w", encoding="utf-8") as f:
                f.write(extracted_text)

            # Optional: Move or copy the original image to the processed folder
            # import shutil
            # shutil.move(image_path, os.path.join(OUTPUT_FOLDER, filename))

            print(f"Saved text to: {txt_path}")

        except Exception as e:
            print(f"Error processing {filename}: {e}")

print("OCR processing complete!")

