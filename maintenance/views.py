from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Membership, Book
from datetime import date, timedelta
from dateutil.relativedelta import relativedelta
from dateutil.relativedelta import relativedelta
from django.db import IntegrityError
from django.contrib import messages

def is_admin(user):
    return user.is_superuser or user.is_staff

@login_required
@user_passes_test(is_admin)
def add_membership(request):
    users = User.objects.filter(is_superuser=False, is_staff=False)
    
    if request.method == 'POST':
        print("POST request received")
        membership_number = request.POST.get('membership_number')
        duration = int(request.POST.get('duration'))
        user_id = request.POST.get('user_id')
        
        print(f"Data: {membership_number}, {duration}, {user_id}")

        if not user_id:
            return render(request, 'maintenance/add_membership.html', {
                'users': users, 
                'error': 'Please select a user.'
            })

        start_date = date.today()
        end_date = start_date + relativedelta(months=duration)
        
        user = User.objects.get(id=user_id)
        
        try:
            Membership.objects.create(
                membership_number=membership_number,
                start_date=start_date,
                end_date=end_date,
                duration=duration,
                user=user
            )
            print("Membership created successfully")
            messages.success(request, 'Membership added successfully!')
            return redirect('dashboard')
        except IntegrityError as e:
            print(f"IntegrityError: {e}")
            return render(request, 'maintenance/add_membership.html', {
                'users': users, 
                'error': 'Membership Number already exists or User already has a membership.'
            })
    
    return render(request, 'maintenance/add_membership.html', {'users': users})

@login_required
@user_passes_test(is_admin)
def update_membership(request):
    if request.method == 'POST':
        membership_number = request.POST.get('membership_number')
        extension = int(request.POST.get('extension'))
        
        try:
            membership = Membership.objects.get(membership_number=membership_number)
            # Extend membership
            membership.end_date = membership.end_date + relativedelta(months=extension)
            membership.save()
            return redirect('dashboard')
        except Membership.DoesNotExist:
             return render(request, 'maintenance/update_membership.html', {'error': 'Membership not found'})
             
    return render(request, 'maintenance/update_membership.html')

@login_required
@user_passes_test(is_admin)
def add_book(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        author = request.POST.get('author')
        isbn = request.POST.get('isbn')
        category = request.POST.get('category')
        Book.objects.create(title=title, author=author, isbn=isbn, category=category)
        return redirect('dashboard') # Or book list
    return render(request, 'maintenance/add_book.html')

@login_required
@user_passes_test(is_admin)
def update_book(request):
    if request.method == 'POST':
        isbn = request.POST.get('isbn')
        book = get_object_or_404(Book, isbn=isbn)
        # Update logic here
        book.title = request.POST.get('title')
        book.author = request.POST.get('author')
        book.category = request.POST.get('category')
        book.save()
        return redirect('dashboard')
    return render(request, 'maintenance/update_book.html')

@login_required
@user_passes_test(is_admin)
def membership_list(request):
    memberships = Membership.objects.all()
    today = date.today()
    return render(request, 'maintenance/membership_list.html', {'memberships': memberships, 'today': today})
