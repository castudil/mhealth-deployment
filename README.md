# HAR MHEALTH System

A full-stack Human Activity Recognition (HAR) system using the MHEALTH dataset. This project demonstrates an end-to-end pipeline from data processing to model deployment with a modern web interface.

## 🚀 Features

-   **Data Pipeline**: Automated downloading, processing, and windowing of MHEALTH sensor data.
-   **Machine Learning**: Random Forest Classifier trained to recognize 12 different physical activities with ~98% accuracy.
-   **Backend API**: Django REST Framework (DRF) service for handling file uploads and serving predictions.
-   **Modern Frontend**: Vue.js 3 + Tailwind CSS dashboard with dark mode, interactive charts, and activity timelines.
-   **Containerization**: Fully Dockerized application for easy deployment.

## 🛠 Tech Stack

-   **Frontend**: Vue.js, Vite, Tailwind CSS, Chart.js
-   **Backend**: Python, Django, Django REST Framework
-   **Database**: PostgreSQL
-   **ML/Data**: Scikit-learn, Pandas, NumPy
-   **DevOps**: Docker, Docker Compose

## 📋 Prerequisites

-   [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed and running.

## 🏁 Quick Start

1.  **Clone the repository**
    ```bash
    git clone <repository-url>
    cd test-antigravity
    ```

2.  **Start the application**
    ```bash
    docker-compose up --build
    ```
    *Note: The first build may take a few minutes as it installs dependencies and builds the frontend.*

3.  **Access the Dashboard**
    Open your browser and navigate to:
    [http://localhost:80](http://localhost:80)

## 🧪 Usage

1.  **Get Data**: If you don't have MHEALTH log files, you can download the dataset using the included script (requires local Python setup) or find them in `data/raw/` if you ran the pipeline locally.
    *Sample files are typically named `mHealth_subject1.log`, etc.*

2.  **Upload**: On the dashboard, click the upload area and select a `.log` file.

3.  **Analyze**: Click "Analyze Activity". The system will process the file, run inference, and display:
    -   **Timeline**: A color-coded bar showing the sequence of activities.
    -   **Statistics**: A bar chart showing the percentage of time spent on each activity.

## 🔧 Local Development (Optional)

If you want to run components individually without Docker:

### Backend
```bash
# Create virtual env
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r backend/requirements.txt

# Run migrations & server
cd backend
python manage.py migrate
python manage.py runserver
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

### Data Pipeline
To retrain the model:
```bash
# Install data science libs
pip install numpy pandas scikit-learn matplotlib seaborn

# Run scripts
python scripts/download_data.py
python scripts/process_data.py
python scripts/train_model.py
```

## 📂 Project Structure

```
.
├── backend/            # Django API
├── frontend/           # Vue.js Application
├── data/               # Data storage
│   ├── raw/            # Original MHEALTH logs
│   ├── processed/      # Windowed data
│   └── models/         # Trained .pkl models
├── scripts/            # Data processing & training scripts
├── docker-compose.yml  # Docker orchestration
└── README.md           # This file
```
