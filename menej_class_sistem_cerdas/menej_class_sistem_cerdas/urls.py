"""menej_class_sistem_cerdas URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
# menej_class_sistem_cerdas/urls.py
from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from data_entry.viewset_api import ContentViewSet

router = routers.DefaultRouter()
router.register('content', ContentViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('data_entry/', include(('data_entry.urls', 'data_entry'), namespace='data_entry')),
    # Endpoint API kamu
    path('api-content/', include(router.urls)),
]
