from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('profile/', views.user_profile, name='user_profile'),
    path('update-profile/', views.update_profile, name='update_profile'),

    # blog paths
    path('create-blog/', views.create_blog, name='create_blog'),
    path('my-blogs/', views.my_blogs, name='my_blogs'),
    path('edit/<int:post_id>/', views.edit_blog, name='edit_blog'),
    path('delete/<int:post_id>/', views.delete_blog, name='delete_blog'),
    path('blog/<int:post_id>/', views.blog_detail, name='blog_detail'),
    path('add-comment/<int:post_id>/', views.add_comment, name='add_comment'),
    path('comment/edit/<int:comment_id>/', views.edit_comment, name='edit_comment'),
    path('comment/delete/<int:comment_id>/', views.delete_comment, name='delete_comment'),
    path('all-blogs/',views.all_blogs, name='all_blogs'),
]

