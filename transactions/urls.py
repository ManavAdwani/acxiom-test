from django.urls import path
from . import views

urlpatterns = [
    path('', views.transactions_home, name='transactions_home'),
    path('issue/', views.issue_book, name='issue_book'),
    path('return/', views.return_book, name='return_book'),
]
