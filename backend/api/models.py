from django.db import models

class ActivityLog(models.Model):
    file = models.FileField(upload_to='uploads/')
    uploaded_at = models.DateTimeField(auto_now_add=True)
    processed = models.BooleanField(default=False)
    results = models.JSONField(null=True, blank=True)

    def __str__(self):
        return f"Log {self.id} - {self.uploaded_at}"
