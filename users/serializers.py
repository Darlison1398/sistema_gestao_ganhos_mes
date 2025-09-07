# users/serializers.py
from rest_framework import serializers
from .models import CustomUser

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['id', 'nome', 'email', 'role', 'manager']
        read_only_fields = ['role', 'manager']  # role e manager podem ser definidos automaticamente


# users/serializers.py (registro com senha)
class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = CustomUser
        fields = ['id', 'nome', 'email', 'password']

    def create(self, validated_data):
        user = CustomUser(
            nome=validated_data['nome'],
            email=validated_data['email'],
            username=validated_data['email']  # necessário para AbstractUser
        )
        user.set_password(validated_data['password'])
        user.save()
        return user


# Serializer específico para registrar um admin principal
class RegisterAdminSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = CustomUser
        fields = ['id', 'nome', 'email', 'password']

    def create(self, validated_data):
        user = CustomUser(
            nome=validated_data['nome'],
            email=validated_data['email'],
            username=validated_data['email'],
            is_staff=True,      # marca como admin
            is_superuser=True   # permissões completas
        )
        user.set_password(validated_data['password'])
        user.save()
        return user
