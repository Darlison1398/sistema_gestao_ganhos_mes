from django.urls import path
from .views import RegisterUserView
from .views import RegisterAdminView, UserListView, DeactivateUserView

urlpatterns = [
    path('register/', RegisterUserView.as_view(), name='register'),
    path('register-admin/', RegisterAdminView.as_view(), name='register-admin'),
    path('all-users/', UserListView.as_view(), name='all-users'),
    path('deactivate/<int:pk>/', DeactivateUserView.as_view(), name='deactivate-user'),
]
