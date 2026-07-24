import kagglehub
from pathlib import Path

# Download latest version
path = kagglehub.dataset_download("shensivam/sroie2019")

print("Path to dataset files: ", path)