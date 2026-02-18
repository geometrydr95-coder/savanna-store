
from django.contrib import admin
from django.urls import path,include
from Storeapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('Storeapp.urls')),
]
