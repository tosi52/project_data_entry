# data_entry/serializers.py
from rest_framework import serializers
from .models import Content

class ContentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Content
        exclude = ['set_view',]  # Mengeluarkan field set_view dari API