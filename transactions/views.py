from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Transaction
from maintenance.models import Book
from django.contrib.auth.models import User
from datetime import date, timedelta

@login_required
def transactions_home(request):
    return render(request, 'transactions/home.html')

@login_required
def issue_book(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        isbn = request.POST.get('isbn')
        days = int(request.POST.get('days', 15))
        
        try:
            user = User.objects.get(username=username)
            
            # Check for active membership
            if not hasattr(user, 'membership'):
                 return render(request, 'transactions/issue_book.html', {'error': 'User does not have a membership'})
            
            if user.membership.end_date < date.today():
                return render(request, 'transactions/issue_book.html', {'error': 'Membership has expired'})

            book = Book.objects.get(isbn=isbn, status='Available')
            
            return_date = date.today() + timedelta(days=days)
            Transaction.objects.create(user=user, book=book, return_date=return_date)
            
            book.status = 'Issued'
            book.save()
            return redirect('transactions_home')
        except (User.DoesNotExist, Book.DoesNotExist):
            return render(request, 'transactions/issue_book.html', {'error': 'Invalid User or Book not available'})
            
    return render(request, 'transactions/issue_book.html')

@login_required
def return_book(request):
    if request.method == 'POST':
        isbn = request.POST.get('isbn')
        try:
            book = Book.objects.get(isbn=isbn, status='Issued')
            transaction = Transaction.objects.filter(book=book, actual_return_date__isnull=True).latest('issue_date')
            
            transaction.actual_return_date = date.today()
            
            # Calculate fine (e.g., $1 per day overdue)
            if transaction.actual_return_date > transaction.return_date:
                overdue_days = (transaction.actual_return_date - transaction.return_date).days
                transaction.fine_amount = overdue_days * 1.00
            
            transaction.save()
            book.status = 'Available'
            book.save()
            
            return render(request, 'transactions/return_book.html', {'transaction': transaction, 'success': True})
        except (Book.DoesNotExist, Transaction.DoesNotExist):
             return render(request, 'transactions/return_book.html', {'error': 'Invalid Book or Transaction not found'})

    return render(request, 'transactions/return_book.html')
