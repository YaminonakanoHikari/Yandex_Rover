from django.urls import path
from .views import home
from .api_views import RoverListCreate

urlpatterns = [
    path('', home, name='home'),
    path('api/rovers/', RoverListCreate.as_view(), name='rovers_api'),
]