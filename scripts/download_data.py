import os
import urllib.request
import zipfile
import shutil

DATASET_URL = "https://archive.ics.uci.edu/ml/machine-learning-databases/00319/MHEALTHDATASET.zip"
RAW_DATA_DIR = os.path.join(os.path.dirname(__file__), "../data/raw")
ZIP_FILE_PATH = os.path.join(RAW_DATA_DIR, "MHEALTHDATASET.zip")

def download_data():
    if not os.path.exists(RAW_DATA_DIR):
        os.makedirs(RAW_DATA_DIR)
    
    print(f"Downloading dataset from {DATASET_URL}...")
    urllib.request.urlretrieve(DATASET_URL, ZIP_FILE_PATH)
    print("Download complete.")

    print("Extracting dataset...")
    with zipfile.ZipFile(ZIP_FILE_PATH, 'r') as zip_ref:
        zip_ref.extractall(RAW_DATA_DIR)
    
    # Cleanup: Move files from subfolder to raw root if needed, or just keep structure
    # The zip usually contains a folder "MHEALTHDATASET"
    extracted_folder = os.path.join(RAW_DATA_DIR, "MHEALTHDATASET")
    if os.path.exists(extracted_folder):
        for item in os.listdir(extracted_folder):
            s = os.path.join(extracted_folder, item)
            d = os.path.join(RAW_DATA_DIR, item)
            if os.path.exists(d):
                if os.path.isdir(d):
                    shutil.rmtree(d)
                else:
                    os.remove(d)
            shutil.move(s, d)
        os.rmdir(extracted_folder)
    
    os.remove(ZIP_FILE_PATH)
    print(f"Dataset ready in {RAW_DATA_DIR}")

if __name__ == "__main__":
    download_data()
