from django.db import transaction
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .models import Current_balance, ExpenseHistory, Contact
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

#import messages framework to display success or error messages to the user.
from django.contrib import messages

# Create your views here.

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('contact')
        Contact.objects.create(name = name)
        return redirect('/contact/')


    context = {'contacts': Contact.objects.all()}    
    
    return render(request, 'contact.html', context)


def login_view(request):

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')


        user = User.objects.filter(username=username)

        if not user.exists():
            messages.error(request, 'User does not exist.')
            return redirect('/login/')  # Redirect back to the login page if the user does not exist

        # Check if the password is correct
        user = authenticate(username=username, password=password)
        if not user:
            messages.error(request, 'Invalid username or password.')
            return redirect('/login/')  # Redirect back to the login page if the credentials are invalid

        login(request, user)  # Log the user in
        return redirect('/')  # Redirect to the index page after successful login

    return render(request, 'login.html')

def register_view(request):

    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        password = request.POST.get('password')

        user  = User.objects.filter(username=username)

        if user.exists():
            messages.error(request, 'User already exists.')
            return redirect('/register/')  # Redirect back to the registration page if the user already exists

        user = User.objects.create(username=username,
                                    first_name=first_name, 
                                    last_name=last_name)

        user.set_password(password)
        user.save()
        
        messages.success(request, 'User created successfully.')
        return redirect('/login/')  # Redirect to the login page after successful registration

    return render(request, 'register.html')

def logout_view(request):
    logout(request)
    return redirect('/login/')  # Redirect to the login page after logout

@login_required(login_url="login")
def index(request):

    if request.method == 'POST':
        description = request.POST.get('description')
        amount = request.POST.get('amount')

        # Process the form data (e.g., save to database, perform calculations, etc.)
        # You can add your logic here to handle the submitted data.
        # print(f"Description: {description}, Amount: {amount}")

        current_balance, _ = Current_balance.objects.get_or_create(id=1)

        expence_type = 'CREDIT' if float(amount) > 0 else 'DEBIT'

        if float(amount) == 0:
            messages.error(request, 'Amount cannot be zero.')
            return redirect('/')

        # print(f"Description: {description}, Amount: {amount}, Expense Type: {expence_type}")
        expence_history = ExpenseHistory.objects.create(
            expense_type=expence_type,
            amount=amount,
            description=description,
            balance =current_balance
        )
        # print(f"Expense History: {expence_history}")

        current_balance.balance += float(expence_history.amount)
        current_balance.save()

        return redirect('/')

    #dump the current balance and expense history to the DB table

    income = sum([transaction.amount for transaction in ExpenseHistory.objects.filter(expense_type='CREDIT')])
    expense = sum([transaction.amount for transaction in ExpenseHistory.objects.filter(expense_type='DEBIT')])

    context = {'transactions': ExpenseHistory.objects.all(), 
               'current_balance': Current_balance.objects.first(),
               'income': income,
               'expense': expense
               }

    return render(request, 'index.html', context)

@login_required(login_url="login")
def remove_transaction(request, transaction_id):
    transaction_history = ExpenseHistory.objects.get(id=transaction_id)

    current_balance, _ = Current_balance.objects.get_or_create(id=1)
    current_balance.balance  = current_balance.balance - transaction_history.amount
    current_balance.save()

    transaction_history.delete()
    return redirect('/')