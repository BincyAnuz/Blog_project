from django.urls import path
from . import views

urlpatterns = [
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin/users/', views.admin_user_list, name='admin_user_list'),
    path('admin/blogs/', views.admin_blog_list, name='admin_blog_list'),
    path('admin/block-user/<int:user_id>/', views.block_user, name='block_user'),
    path('admin/delete-user/<int:user_id>/', views.delete_user, name='delete_user'),
    path('admin/delete-post/<int:post_id>/', views.delete_post, name='delete_post'),
]
