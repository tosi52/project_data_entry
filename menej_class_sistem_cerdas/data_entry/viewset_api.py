# data_entry/viewset_api.py
from rest_framework import viewsets, permissions
from rest_framework.authentication import TokenAuthentication
from .models import Content
from .serializers import ContentSerializer

class ContentViewSet(viewsets.ModelViewSet):
    queryset = Content.objects.all()
    serializer_class = ContentSerializer
    # Untuk sementara, jika ingin bisa diakses tanpa login (public API), 
    # kamu bisa mengomentari 2 baris di bawah ini memakai tanda #
    authentication_classes = (TokenAuthentication,)
    permissions_classes = (permissions.IsAuthenticated,)