from django.urls import path
from . import views

urlpatterns = [
    path('', views.chat_page, name='chat'),
    path('send/', views.send_message, name='send'),
    path('delete/<int:msg_id>/', views.delete_message, name='delete'),
    path('admin-panel/', views.admin_panel, name='admin_panel'),
]
