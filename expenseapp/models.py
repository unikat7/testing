from django.db import models
from django.contrib.auth.models import User
# Create your models here.
transactiontype=[
    ('credit','credit'),
    ('debit','debit'),
]
taxtype=[
    ('flat','flat'),
    ('percentage','percentage'),
]



class ExpenseIncome(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    title=models.CharField(max_length=20)
    description=models.TextField()
    amount=models.DecimalField(max_digits=10,decimal_places=2)
    transaction_type=models.CharField(max_length=10,choices=transactiontype)
    tax_type=models.CharField(max_length=20,choices=taxtype)
    tax=models.DecimalField(max_digits=100,default=0,decimal_places=2)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)


    @property
    def total(self):
        if self.tax_type=='flat':
            return self.amount+ self.tax
        if self.tax_type=='percentage':
            return self.amount+((self.amount*self.tax)/100)
    
    def __str__(self):
        return self.title
        



    