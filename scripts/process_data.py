import os
import numpy as np
import pandas as pd
import pickle

RAW_DATA_DIR = os.path.join(os.path.dirname(__file__), "../data/raw")
PROCESSED_DATA_DIR = os.path.join(os.path.dirname(__file__), "../data/processed")

# MHEALTH Dataset Constants
SAMPLING_RATE = 50  # Hz
WINDOW_SECONDS = 2
OVERLAP_PERCENT = 0.5
WINDOW_SIZE = int(SAMPLING_RATE * WINDOW_SECONDS)  # 100 samples
STEP_SIZE = int(WINDOW_SIZE * (1 - OVERLAP_PERCENT))  # 50 samples

# Columns based on dataset description (23 columns)
# Column 23 is the label (0-12). 0 is null class.
COLUMNS = [
    "acc_chest_x", "acc_chest_y", "acc_chest_z",
    "ecg_1", "ecg_2",
    "acc_ankle_x", "acc_ankle_y", "acc_ankle_z",
    "gyro_ankle_x", "gyro_ankle_y", "gyro_ankle_z",
    "mag_ankle_x", "mag_ankle_y", "mag_ankle_z",
    "acc_arm_x", "acc_arm_y", "acc_arm_z",
    "gyro_arm_x", "gyro_arm_y", "gyro_arm_z",
    "mag_arm_x", "mag_arm_y", "mag_arm_z",
    "label"
]

def process_data():
    if not os.path.exists(PROCESSED_DATA_DIR):
        os.makedirs(PROCESSED_DATA_DIR)

    all_X = []
    all_y = []

    files = [f for f in os.listdir(RAW_DATA_DIR) if f.startswith("mHealth_subject") and f.endswith(".log")]
    files.sort()

    print(f"Found {len(files)} log files.")

    for file in files:
        file_path = os.path.join(RAW_DATA_DIR, file)
        print(f"Processing {file}...")
        
        try:
            df = pd.read_csv(file_path, sep="\t", header=None, names=COLUMNS)
        except Exception as e:
            print(f"Error reading {file}: {e}")
            continue

        # Filter out null class (label 0) if desired, or keep it. 
        # Usually 0 is 'null' activity, often removed in HAR unless detecting 'nothing'.
        # Let's remove 0 for cleaner activity classification.
        df = df[df["label"] != 0].reset_index(drop=True)

        data = df.drop(columns=["label"]).values
        labels = df["label"].values

        # Sliding window
        for i in range(0, len(data) - WINDOW_SIZE + 1, STEP_SIZE):
            window_data = data[i : i + WINDOW_SIZE]
            window_label = labels[i : i + WINDOW_SIZE]

            # Assign label to window based on mode (most frequent label)
            # In MHEALTH, blocks are usually contiguous, but good to be safe
            from scipy import stats
            mode_label = stats.mode(window_label, keepdims=True)[0][0]

            all_X.append(window_data)
            all_y.append(mode_label)

    X = np.array(all_X)
    y = np.array(all_y)

    print(f"Processed data shape: X={X.shape}, y={y.shape}")

    # Save processed data
    with open(os.path.join(PROCESSED_DATA_DIR, "X.pkl"), "wb") as f:
        pickle.dump(X, f)
    with open(os.path.join(PROCESSED_DATA_DIR, "y.pkl"), "wb") as f:
        pickle.dump(y, f)
    
    print("Data processing complete.")

if __name__ == "__main__":
    process_data()
