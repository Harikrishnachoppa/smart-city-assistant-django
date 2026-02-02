from django.db import models
from django.utils import timezone


class SearchHistory(models.Model):
    location = models.CharField(max_length=200)
    weather_json = models.JSONField(null=True, blank=True)
    hospitals_json = models.JSONField(null=True, blank=True)
    tourism_json = models.JSONField(null=True, blank=True)
    timestamp = models.DateTimeField(default=timezone.now)
    
    class Meta:
        verbose_name = "Search History"
        verbose_name_plural = "Search Histories"
        ordering = ['-timestamp']
    
    def __str__(self):
        return f"{self.location} - {self.timestamp.strftime('%Y-%m-%d %H:%M')}"
