from django.urls import path
from . import views

app_name = 'healthcare'

urlpatterns = [
    path('', views.healthcare_view, name='healthcare'),
]
