import os
import pickle
import numpy as np
import pandas as pd
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework import status
from django.conf import settings
from .models import ActivityLog
from .serializers import ActivityLogSerializer
from scipy import stats

# Load model at startup
MODEL_PATH = os.path.join(settings.BASE_DIR, '../data/models/rf_model.pkl')
try:
    with open(MODEL_PATH, 'rb') as f:
        MODEL = pickle.load(f)
except Exception as e:
    print(f"Error loading model: {e}")
    MODEL = None

class UploadView(APIView):
    parser_classes = (MultiPartParser, FormParser)

    def post(self, request, *args, **kwargs):
        file_serializer = ActivityLogSerializer(data=request.data)
        if file_serializer.is_valid():
            file_serializer.save()
            return Response(file_serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(file_serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class PredictView(APIView):
    def post(self, request, pk, *args, **kwargs):
        try:
            log = ActivityLog.objects.get(pk=pk)
        except ActivityLog.DoesNotExist:
            return Response({"error": "Log not found"}, status=status.HTTP_404_NOT_FOUND)

        if not MODEL:
            return Response({"error": "Model not loaded"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        # Process file
        file_path = log.file.path
        try:
            # MHEALTH format processing
            # 23 columns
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
            
            # Read file, handling potential header/no-header issues
            # Assuming standard MHEALTH log without header
            df = pd.read_csv(file_path, sep="\t", header=None, names=COLUMNS)
            
            # Drop label column if it exists (for inference we might not have it, or ignore it)
            # But MHEALTH logs usually have it. Let's drop it for prediction input.
            if "label" in df.columns:
                data = df.drop(columns=["label"]).values
            else:
                data = df.values

            # Sliding window
            SAMPLING_RATE = 50
            WINDOW_SECONDS = 2
            WINDOW_SIZE = int(SAMPLING_RATE * WINDOW_SECONDS)
            STEP_SIZE = int(WINDOW_SIZE * 0.5)

            predictions = []
            timeline = []

            for i in range(0, len(data) - WINDOW_SIZE + 1, STEP_SIZE):
                window_data = data[i : i + WINDOW_SIZE]
                
                # Flatten
                window_flat = window_data.reshape(1, -1)
                
                # Predict
                pred = MODEL.predict(window_flat)[0]
                predictions.append(int(pred))
                
                # Timeline entry (start_time, end_time, activity)
                start_time = i / SAMPLING_RATE
                end_time = (i + WINDOW_SIZE) / SAMPLING_RATE
                timeline.append({
                    "start": start_time,
                    "end": end_time,
                    "activity": int(pred)
                })

            # Calculate stats
            counts = pd.Series(predictions).value_counts(normalize=True).to_dict()
            
            results = {
                "timeline": timeline,
                "stats": counts
            }

            log.results = results
            log.processed = True
            log.save()

            return Response(results, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
