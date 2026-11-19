from django.urls import path

from . import views

urlpatterns = [
    # normal pages
    path('', views.home, name='home'),
    path('repositories/', views.repo_list, name='repo_list'),
    path('repo/<int:repo_id>/', views.repo_detail, name='repo_detail'),
    path('user/<str:username>/', views.profile, name='profile'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('help/', views.help_page, name='help'),

    # CRUD (login required)
    path('new/', views.repo_create, name='repo_create'),
    path('repo/<int:repo_id>/edit/', views.repo_update, name='repo_update'),
    path('repo/<int:repo_id>/delete/', views.repo_delete, name='repo_delete'),

    # authentication
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('logout/', views.logout_view, name='logout'),

    # REST API
    path('api/repos/', views.api_repos, name='api_repos'),
    path('api/repos/<int:repo_id>/', views.api_repo_delete, name='api_repo_delete'),
]
