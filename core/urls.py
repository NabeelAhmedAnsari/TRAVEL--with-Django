from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('destination/', views.destination, name='destination'),
    path('packages/', views.packages, name='packages'),
    path('package-details/', views.package_details, name='package-details'),  # ← add this
    path('Gallery/', views.Gallery, name='Gallery'),
    path('contact/', views.contact, name='contact'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
]