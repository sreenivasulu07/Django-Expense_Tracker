from django.contrib import admin
from django.contrib.admin import action

# Register your models here.

from tracker.models import Current_balance, ExpenseHistory, RequestLogs

admin.site.site_header = "Expense Tracker Admin"
admin.site.site_title = "Expense Tracker Admin Portal"
# admin.site.site_url = "Expense Tracker"

admin.site.register(Current_balance)


#add actions to the ExpenseHistoryAdmin class to display the age of the transaction based on the amount.
# @action(description='Mark selected transactions as positive')
# def mark_as_positive(modeladmin, request, queryset):
#     queryset.update(amount=abs(queryset.amount))

class ExpenseHistoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'expense_type', 'amount', 'description', 'balance', 'created_at', 'display_age')
    list_filter = ('expense_type', 'created_at')
    search_fields = ('description',)
    ordering = ('-created_at',)

    def display_age(self, obj):

        if obj.amount > 0:
            return "Positive"

        return "Negative"

admin.site.register(ExpenseHistory, ExpenseHistoryAdmin)