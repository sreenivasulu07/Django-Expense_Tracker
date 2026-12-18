from django.db import transaction
from django.shortcuts import render, redirect

from .models import Current_balance, ExpenseHistory

# Create your views here.

def index(request):

    if request.method == 'POST':
        description = request.POST.get('description')
        amount = request.POST.get('amount')

        # Process the form data (e.g., save to database, perform calculations, etc.)
        # You can add your logic here to handle the submitted data.
        # print(f"Description: {description}, Amount: {amount}")

        current_balance, _ = Current_balance.objects.get_or_create(id=1)

        expence_type = 'CREDIT' if float(amount) > 0 else 'DEBIT'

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


def remove_transaction(request, transaction_id):
    transaction_history = ExpenseHistory.objects.get(id=transaction_id)

    current_balance, _ = Current_balance.objects.get_or_create(id=1)
    current_balance.balance  = current_balance.balance - transaction_history.amount
    current_balance.save()

    transaction_history.delete()
    return redirect('/')