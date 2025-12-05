from django.urls import path
from accounts import views

urlpatterns = [
    path('register/',views.userRegistration,name='register'),
    path('',views.loginPage,name='login'),
    path('admin_view/',views.admin_view,name='admin_view'),
    path('logout/',views.logout_view,name='logout_view'),
    path('forgot-password/',views.forgot_password,name='forgot_password'),
    path('reset-password/<str:username>/', views.reset_password, name='reset_password'),
]