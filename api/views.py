from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Ganho
from .serializers import GanhoSerializer

class GanhoViewSet(viewsets.ModelViewSet):
    queryset = Ganho.objects.all()
    serializer_class = GanhoSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user  # usuário que está fazendo a requisição
        return Ganho.objects.filter(usuario=user)  # só retorna os ganhos desse usuário
    
    def perform_create(self, serializer):
        serializer.save(usuario=self.request.user)
