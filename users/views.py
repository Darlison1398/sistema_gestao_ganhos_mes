from django.shortcuts import render

from rest_framework import viewsets, generics, permissions
from .models import CustomUser
from .serializers import UserSerializer, RegisterSerializer, RegisterAdminSerializer

# Endpoint para registrar novos usuários
class RegisterUserView(generics.CreateAPIView):
    queryset = CustomUser.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]  # Qualquer pessoa pode se registrar

# ViewSet para gerenciar usuários (list, retrieve, update, delete)
class UserViewSet(viewsets.ModelViewSet):
    queryset = CustomUser.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]  # Só usuários logados

    # Filtrar para mostrar apenas funcionários de um manager, se não for admin principal
    def get_queryset(self):
        user = self.request.user
        if user.role == 'ADMIN':
            return CustomUser.objects.all()
        return CustomUser.objects.filter(manager=user)
    
class RegisterAdminView(generics.CreateAPIView):
    queryset = CustomUser.objects.all()
    serializer_class = RegisterAdminSerializer
    permission_classes = [permissions.IsAdminUser]  # só admins podem criar outros admins
    
# Visualizar todos os usuários
class UserListView(generics.ListAPIView):
    queryset = CustomUser.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAdminUser]
    
# Desativar usuário (soft delete ou inativar)
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

class DeactivateUserView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def post(self, request, pk):
        try:
            user = CustomUser.objects.get(pk=pk)
            user.is_active = False  # desativa o usuário
            user.save()
            return Response({'status': 'usuário desativado'})
        except CustomUser.DoesNotExist:
            return Response({'error': 'usuário não encontrado'}, status=status.HTTP_404_NOT_FOUND)

