from django.urls import path

from apps.services.views import ServiceListView, ServiceDetailView, AboutView

app_name = 'services'

urlpatterns = [
    path('', ServiceListView.as_view(), name='service_list'),
    path('about/', AboutView.as_view(), name='about'),
    path('<slug:slug>/', ServiceDetailView.as_view(), name='service_detail'),
]