from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from maintenance.models import Book
from transactions.models import Transaction
from datetime import date

@login_required
def reports_home(request):
    return render(request, 'reports/home.html')

@login_required
def book_list(request):
    books = Book.objects.all()
    return render(request, 'reports/book_list.html', {'books': books})

@login_required
def overdue_books(request):
    # Find transactions where return_date < today AND actual_return_date is NULL
    overdue_transactions = Transaction.objects.filter(
        return_date__lt=date.today(),
        actual_return_date__isnull=True
    )
    return render(request, 'reports/overdue_books.html', {'transactions': overdue_transactions})

@login_required
def user_history(request):
    # Get transactions for the current user
    transactions = Transaction.objects.filter(user=request.user).order_by('-issue_date')
    return render(request, 'reports/user_history.html', {'transactions': transactions})
