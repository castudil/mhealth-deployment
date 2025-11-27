import os
import pickle
import json
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score

PROCESSED_DATA_DIR = os.path.join(os.path.dirname(__file__), "../data/processed")
MODELS_DIR = os.path.join(os.path.dirname(__file__), "../data/models")

def train_model():
    if not os.path.exists(MODELS_DIR):
        os.makedirs(MODELS_DIR)

    print("Loading processed data...")
    with open(os.path.join(PROCESSED_DATA_DIR, "X.pkl"), "rb") as f:
        X = pickle.load(f)
    with open(os.path.join(PROCESSED_DATA_DIR, "y.pkl"), "rb") as f:
        y = pickle.load(f)

    # Flatten X for Random Forest (samples, window_size * channels)
    # X shape is (N, 100, 23) -> (N, 2300)
    n_samples, window_size, n_channels = X.shape
    X_flat = X.reshape(n_samples, window_size * n_channels)
    
    print(f"Data loaded. Shape: {X_flat.shape}")

    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X_flat, y, test_size=0.2, random_state=42)

    print("Training Random Forest Classifier...")
    clf = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
    clf.fit(X_train, y_train)

    print("Evaluating model...")
    y_pred = clf.predict(X_test)
    
    accuracy = accuracy_score(y_test, y_pred)
    print(f"Accuracy: {accuracy:.4f}")

    report = classification_report(y_test, y_pred, output_dict=True)
    
    # Save metrics
    metrics = {
        "accuracy": accuracy,
        "classification_report": report
    }
    with open(os.path.join(MODELS_DIR, "metrics.json"), "w") as f:
        json.dump(metrics, f, indent=4)

    # Save Confusion Matrix plot
    cm = confusion_matrix(y_test, y_pred)
    plt.figure(figsize=(10, 8))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
    plt.title('Confusion Matrix')
    plt.ylabel('True Label')
    plt.xlabel('Predicted Label')
    plt.savefig(os.path.join(MODELS_DIR, "confusion_matrix.png"))
    plt.close()

    # Save Model
    model_path = os.path.join(MODELS_DIR, "rf_model.pkl")
    with open(model_path, "wb") as f:
        pickle.dump(clf, f)
    
    print(f"Model saved to {model_path}")
    print("Training complete.")

if __name__ == "__main__":
    train_model()
