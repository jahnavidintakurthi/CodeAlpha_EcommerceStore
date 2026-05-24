from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views

urlpatterns = [

    # ADMIN
    path('admin/', admin.site.urls),

    # STORE APP
    path('', include('store.urls')),

    # LOGIN PAGE
    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='store/login.html'
        ),
        name='login'
    ),

    # LOGOUT
    path(
        'logout/',
        auth_views.LogoutView.as_view(
            next_page='home'
        ),
        name='logout'
    ),
]