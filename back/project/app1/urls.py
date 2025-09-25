from  django.urls import path
from . views import *
urlpatterns = [
    path("CreateView/", CreateView.as_view(), name="CreateView"),
    path('stripe/create-checkout/', CreateStripeCheckoutSession.as_view(), name='stripe-checkout'),
]
