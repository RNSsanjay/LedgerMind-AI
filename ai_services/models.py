from django.conf import settings
from django.db import models


class AIInteraction(models.Model):
    PROVIDER_CHOICES = [
        ("gemini", "Google Gemini"),
        ("groq", "Groq"),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
    )
    module = models.CharField(max_length=50, default="general")
    provider = models.CharField(max_length=20, choices=PROVIDER_CHOICES)
    prompt = models.TextField()
    response = models.TextField()
    agent_id = models.CharField(max_length=50, blank=True)
    workflow_id = models.CharField(max_length=50, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.provider} @ {self.created_at:%Y-%m-%d %H:%M}"
