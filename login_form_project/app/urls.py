from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),        # 👈 Home page
    path('login/', views.login_view, name='login'),
    path('contact/', views.contact_view, name='contact'),
    path('logout/', views.logout_view, name='logout'),
]
