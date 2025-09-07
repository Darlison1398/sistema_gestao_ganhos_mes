from rest_framework import serializers
from .models import Ganho

class GanhoSerializer(serializers.ModelSerializer):
    
    usuario = serializers.ReadOnlyField(source='usuario.username')
    
    class Meta:
        
        model = Ganho
        fields = '__all__'   # exporta todos os campos do model
