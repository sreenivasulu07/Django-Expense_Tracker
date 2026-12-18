from . import views
from django.urls import path

urlpatterns = [
    path('', views.index, name='index'),
    path('remove_transaction/<int:transaction_id>/', views.remove_transaction, name='remove_transaction'),
]