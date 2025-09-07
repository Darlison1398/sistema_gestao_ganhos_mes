from django.db import models
from django.contrib.auth.models import User
from django.conf import settings

class Ganho(models.Model):
    id = models.AutoField(primary_key=True)
    descricao = models.CharField(max_length=255)
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    data_criacao = models.DateTimeField(auto_now_add=True)
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,  # 👈 use isso em vez de User
        on_delete=models.CASCADE,
        related_name='ganhos'
    )

    def __str__(self):
        return f'{self.descricao} - {self.valor}'