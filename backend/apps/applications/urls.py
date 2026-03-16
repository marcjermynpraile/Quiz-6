from django.urls import path
from . import views

urlpatterns = [
    path('apply/', views.submit_application_view, name='apply'),
    path('list/', views.ListApplicationView.as_view(), name='list_applications'),
    path('<int:pk>/approve/', views.approve_application_view, name='approve_application'),
    path('<int:pk>/decline/', views.decline_application_view, name='decline_application'),
]
