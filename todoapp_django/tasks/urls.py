from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='task-list'),  # List tasks / main page
    path('toggle/<int:pk>/', views.toggle_completed, name='toggle-completed'),  # Toggle task complete
]
