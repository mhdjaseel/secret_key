from django.db import models
from django.contrib.auth.models import User


# Create your models here.

class Payments(models.Model):
    paid_by=models.ForeignKey(User, related_name='payments', on_delete=models.CASCADE,null=True, blank=True)
    currency=models.CharField( max_length=50,default='usd')
    amount=models.DecimalField( max_digits=10, decimal_places=2)
    created_at=models.DateField( auto_now_add=False)
    stripe_payment_id=models.CharField( max_length=50,null=True,blank=True)