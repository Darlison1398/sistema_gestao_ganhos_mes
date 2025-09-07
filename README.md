# 📌 Gestão de Ganhos Mensais (API Django + MySQL)

## 📖 Visão Geral
Esta aplicação é uma **API REST** desenvolvida com **Django + Django REST Framework**, que permite gerenciar ganhos mensais de usuários.  
Ela possui autenticação baseada em **tokens** e diferencia entre dois tipos de usuários:

- **Usuário comum (FUNCIONÁRIO):**
  - Pode registrar seus próprios ganhos.
  - Pode listar, editar e excluir apenas os seus ganhos.
  - Pode visualizar apenas os seus dados.

- **Usuário administrador (ADMIN):**
  - Pode visualizar todos os usuários.
  - Pode visualizar todos os ganhos cadastrados no sistema.
  - Pode desativar usuários.
  - Pode criar outros administradores.

---

## ⚙️ Tecnologias
- Python 3.13+
- Django 5.x
- Django REST Framework
- MySQL

---

## 🗄️ Configuração do Banco de Dados

Antes de rodar a aplicação, você precisa criar um banco MySQL:

```sql
CREATE DATABASE gestao_ganhos CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

Em seguida, configure as credenciais no arquivo gestao_ganhos_mes/settings.py:

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'gestao_ganhos',
        'USER': 'root',          # seu usuário MySQL
        'PASSWORD': 'sua_senha', # sua senha MySQL
        'HOST': 'localhost',
        'PORT': '3306',
    }
}

# 🚀 Como Rodar o Projeto
### Clone o repositório;
### Ative o ambiente virtual "venv";
### Intale as dependências:
    pip install -r requirements.txt

### Rode as migrações para criar as tabelas no banco:
    - python manage.py makemigrations
    - manage.py migrate

## Execute o comando abaixo para rodar a aplicação: 
    - python manage.py runserver

## Use uma ferramenta para testar a api, pode ser o Postman ou o Insomnia

#📍 Endpoints Principais
- Registrar usuário
   - POST http://localhos:8000/api/users/register/
    {
        "nome": "Teste Silva",
        "email": "Teste@gmail.com",
        "password": "Teste123"
    }

- Fazer login
    - POST http://localhost:8000/api/token/
    {
	    "username": "Teste@gmail.com",
        "password": "Teste123"
    }

- Registrar um ganho
    - POST http://localhost:8000/api/ganhos/ 
    {
        "descricao": "Corte + Shampoo",
        "valor": 70.0
    }

- Ver lista de ganhos
    - GET http://localhost:8000/api/ganhos   

- Ver ganho específico
    - GET http://localhost:8000/api/ganhos/id/


## Lembrando que, após o login, vc deve pegar o token que o sistema te retornar e envoar ele no header de cada requisição. Caso o contrário, o teste não dará certo.   

