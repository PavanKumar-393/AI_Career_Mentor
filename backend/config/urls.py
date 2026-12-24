
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/accounts/', include('accounts.urls')),
    path('api/mentor/', include('mentor.urls')),
    path('api/learning/', include('learning.urls')),
    path('api/careers/', include('careers.urls')),
]
