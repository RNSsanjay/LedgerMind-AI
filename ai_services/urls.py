from django.urls import path

from . import views

urlpatterns = [
    path("", views.ai_hub, name="ai_hub"),
    path("api/chat/", views.chat_api, name="ai_chat_api"),
    path("api/agent/", views.agent_api, name="ai_agent_api"),
    path("api/workflow/", views.workflow_api, name="ai_workflow_api"),
]
