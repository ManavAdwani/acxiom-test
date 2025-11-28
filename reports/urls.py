from django.urls import path
from . import views

urlpatterns = [
    path('', views.reports_home, name='reports_home'),
    path('books/', views.book_list, name='book_list'),
    path('overdue/', views.overdue_books, name='overdue_books'),
    path('history/', views.user_history, name='user_history'),
]
