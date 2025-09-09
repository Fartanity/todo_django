from django.contrib import admin
from django.urls import path, include
from tasks import views as task_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('tasks.urls')),  # tasks
    path('donations/', include('donations.urls')),  # donations

    # Authentication (custom)
    path('register/', task_views.register_view, name='register'),
    path('login/', task_views.login_view, name='login'),
    path('logout/', task_views.logout_view, name='logout'),
]

