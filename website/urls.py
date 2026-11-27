from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('repositories/', views.repo_list, name='repo_list'),
    path('products/', views.repo_list, name='products'),
    path('user/<str:username>/', views.profile, name='profile'),
    path('user/<str:username>/repositories/', views.repo_list, name='user_repo_list'),
    path('product/<str:username>/', views.profile, name='product_detail'),
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('logout/', views.logout_view, name='logout'),
]
