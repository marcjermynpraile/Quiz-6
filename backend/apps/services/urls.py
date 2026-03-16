from django.urls import path
from . import views

urlpatterns = [
    path('list/', views.ServiceListView.as_view(), name='service_list'),
    path('<int:pk>/', views.ServiceDetailView.as_view(), name='service_detail'),
    path('manage/', views.SellerServiceManageView.as_view(), name='service_manage'),
    path('manage/<int:pk>/', views.SellerServiceDetailView.as_view(), name='service_manage_detail'),
]
