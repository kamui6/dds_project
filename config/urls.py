from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('dds_app.api_urls')),
    path('', include('dds_app.urls')),
]
