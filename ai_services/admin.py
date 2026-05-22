from django.contrib import admin

from .models import AIInteraction


@admin.register(AIInteraction)
class AIInteractionAdmin(admin.ModelAdmin):
    list_display = ("provider", "module", "agent_id", "user", "created_at")
    list_filter = ("provider", "module")
    search_fields = ("prompt", "response")
