from django.urls import path
from .views import UploadView, PredictView

urlpatterns = [
    path('upload/', UploadView.as_view(), name='upload'),
    path('predict/<int:pk>/', PredictView.as_view(), name='predict'),
]
