from django.urls import path

from src.modules.assistant.presentation.views import answer_question

app_name = "assistant"

urlpatterns = [
    path("responder/", answer_question, name="answer"),
]
