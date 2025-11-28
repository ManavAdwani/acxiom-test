from django.urls import path
from . import views

urlpatterns = [
    path('add-membership/', views.add_membership, name='add_membership'),
    path('update-membership/', views.update_membership, name='update_membership'),
    path('add-book/', views.add_book, name='add_book'),
    path('update-book/', views.update_book, name='update_book'),
    path('memberships/', views.membership_list, name='membership_list'),
]
