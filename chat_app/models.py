from django.db import models
from django.utils import timezone


class Message(models.Model):
    text = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"Message: {self.text[:50]}..."

    class Meta:
        ordering = ['-created_at']
