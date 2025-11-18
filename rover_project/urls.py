from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('rover.urls')),
    #path('api/', include('rover.urls')),  # все ваши view берутся из приложения rover
]