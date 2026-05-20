from django.urls import path
from .views import register_view

app_name = 'accounts'

urlpatterns = [
    path('', register_view, name='register_root'),
    path('register/', register_view, name='register'),
]
