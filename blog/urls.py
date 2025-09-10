from django.urls import path
from . import views

urlpatterns = [
    # URL for the list of all posts (e.g., your homepage)
    path('', views.post_list, name='post_list'),
    
    # URL to view posts filtered by a specific tag
    path('tag/<slug:tag_slug>/', views.post_list, name='post_list_by_tag'),
    
    # URL for a single post detail page, using the slug as the identifier
    path('post/<slug:slug>/', views.post_detail, name='post_detail'),
]
