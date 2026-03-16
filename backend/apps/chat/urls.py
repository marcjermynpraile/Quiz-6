from django.urls import path
from . import views

urlpatterns = [
    path('ask/', views.ai_chatbot_view, name='ask_chatbot'),
]
