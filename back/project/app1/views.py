from django.shortcuts import render
from rest_framework.generics import CreateAPIView,ListAPIView
from django.contrib.auth.models import User
from . serializers import *
import stripe
from django.conf import settings
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from datetime import date
stripe.api_key = settings.STRIPE_SECRET_KEY

from .models import Payments
# Create your views here.

class CreateView(CreateAPIView):
    serializer_class=CreateAccountSerializer
    queryset=User.objects.all()





class CreateStripeCheckoutSession(APIView):

    def post(self, request):
        amount = request.data.get("amount")
        paid_by_label = request.data.get("paid_by")  # Just the label (product name)
        currency = request.data.get("currency")

        if not amount or not paid_by_label:
            return Response({"error": "Amount and paid_by are required."},
                            status=status.HTTP_400_BAD_REQUEST)

        try:
            YOUR_DOMAIN = "http://localhost:3000"

            # Stripe expects amount in cents
            stripe_amount = int(float(amount) * 100)

            # Create Stripe session
            session = stripe.checkout.Session.create(
                payment_method_types=['card'],
                line_items=[{
                    'price_data': {
                        'currency': currency,
                        'product_data': {
                            'name': paid_by_label,
                        },
                        'unit_amount': stripe_amount,
                    },
                    'quantity': 1,
                }],
                mode='payment',
                success_url=YOUR_DOMAIN + '/success',
                cancel_url=YOUR_DOMAIN + '/cancel',
                metadata={
                    "user_id": str(request.user.id),
                    "paid_by": paid_by_label,
                }
            )

            # Save payment to the database
            Payments.objects.create(
                paid_by=None,
                currency=currency,
                amount=amount,  # This is DecimalField — keep it as-is
                created_at=date.today(),  # Set current date
                stripe_payment_id=session.id
            )

            return Response({'sessionId': session.id}, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
