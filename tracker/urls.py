from . import views
from django.urls import path

urlpatterns = [
    path('', views.index, name='index'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('contact/', views.contact, name = 'contact'),
    path('remove_transaction/<int:transaction_id>/', views.remove_transaction, name='remove_transaction'),
]