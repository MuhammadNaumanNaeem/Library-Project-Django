from django.urls import path
from . import views

urlpatterns = [
    path('books/add/', views.add_book, name='add_book'),
    path('books/detail/<int:id>', views.book_detail, name='book_detail'),
    path('authors/add/', views.add_author, name='add_author'),
    path('authors/detail/<int:id>', views.author_detail, name='author_detail'),
]
