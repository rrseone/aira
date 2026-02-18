from django.urls import path

from apps.aira.views import HomePageView

app_name = 'aira'

urlpatterns = [
    path('', HomePageView.as_view(), name='home'),
]