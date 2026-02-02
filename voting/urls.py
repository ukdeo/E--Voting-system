from django.urls import path
from . import views

urlpatterns = [
    # Public URLs
    path('', views.home, name='home'),
    path('register/', views.voter_register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    
    # Voter URLs
    path('dashboard/', views.voter_dashboard, name='voter_dashboard'),
    path('vote/', views.cast_vote, name='cast_vote'),
    path('results/', views.view_results, name='view_results'),
    
    # Admin URLs
    path('admin/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin/positions/', views.manage_positions, name='manage_positions'),
    path('admin/positions/<int:pk>/update/', views.update_position, name='update_position'),
    path('admin/positions/<int:pk>/delete/', views.delete_position, name='delete_position'),
    path('admin/candidates/', views.manage_candidates, name='manage_candidates'),
    path('admin/candidates/<int:pk>/update/', views.update_candidate, name='update_candidate'),
    path('admin/candidates/<int:pk>/delete/', views.delete_candidate, name='delete_candidate'),
    path('admin/voters/', views.manage_voters, name='manage_voters'),
    path('admin/reset-votes/', views.reset_votes, name='reset_votes'),
    path('admin/toggle-voting/', views.toggle_voting, name='toggle_voting'),
]
