from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.create_order_view, name='create_order'),
    path('history/', views.UserOrderHistoryView.as_view(), name='order_history'),
]
