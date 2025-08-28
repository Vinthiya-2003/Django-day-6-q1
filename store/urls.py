from django.urls import path
from . import views

urlpatterns = [
    path('', views.book_list, name='book_list'),
    path('authors/', views.author_list, name='author_list'),
    path('categories/', views.category_list, name='category_list'),
    path('author/<int:pk>/', views.author_detail, name='author_detail'),
    path('category/<int:pk>/', views.category_detail, name='category_detail'),
    path('book/<int:pk>/', views.book_detail, name='book_detail'),
]
