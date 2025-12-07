from django.urls import path
from . import views

app_name = 'legal'

urlpatterns = [
    path('privacy/', views.privacy_policy_view, name='privacy'),
    path('terms/', views.terms_of_service_view, name='terms'),
]

