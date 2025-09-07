from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    nome = models.CharField(max_length=150)
    email = models.EmailField(unique=True)

    ROLE_CHOICES = (
        ('ADMIN', 'Admin Principal'),
        ('FUNCIONARIO', 'Funcionário'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='FUNCIONARIO')

    # Campo que indica quem é o gerente/dono desse usuário
    manager = models.ForeignKey(
        'self',                # referencia outro usuário do mesmo modelo
        null=True,             # pode ser nulo (ex: admin principal)
        blank=True,            # pode ficar em branco no formulário
        on_delete=models.SET_NULL,  # se o gerente for excluído, mantém o usuário
        related_name='funcionarios'  # permite acessar os funcionários de um manager
    )

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', 'nome']

    def __str__(self):
        return f"{self.email} ({self.role})"
