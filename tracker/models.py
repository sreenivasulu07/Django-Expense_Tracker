from django.db import models

# Create your models here.

class Current_balance(models.Model):
    balance = models.FloatField(default=0.0)


    def __str__(self):
        return f"Current Balance: {self.balance}"

class ExpenseHistory(models.Model):
    balance = models.ForeignKey(Current_balance, on_delete=models.CASCADE)

    expense_type = models.CharField(choices=[
        ('CREDIT', 'CREDIT'),
        ('DEBIT', 'DEBIT')
    ], max_length=100)

    amount = models.FloatField()
    description = models.TextField(blank=True, null=True, max_length=500)
    created_at = models.DateTimeField(auto_now=True)


class Contact(models.Model):
    name = models.CharField(max_length=100, null=True, blank=True)


from django.db.models.signals import post_save
from django.dispatch import receiver

@receiver(post_save, sender=Contact)
def contact_object_created(sender, instance, created, **kwargs):
    print('Contact Created')

#this model is used to log the request information for debugging and analysis purposes.
class RequestLogs(models.Model):
    request_info = models.TextField()
    request_type = models.CharField(max_length=100)
    request_method = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
