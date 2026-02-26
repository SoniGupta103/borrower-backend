from django.urls import path
from .views import VerificationStatusView

urlpatterns = [
    path("kyc/", VerificationStatusView.as_view(), name="kyc-verification"),
]
#----------------------
# Kyc verification
#----------------------
from django.urls import path
from . import views

urlpatterns = [
    path("status/", views.kyc_status, name="kyc_status"),
    path("aadhar/", views.verify_aadhar, name="verify_aadhar"),
    path("pan/", views.verify_pan, name="verify_pan"),
    path("digilocker/", views.connect_digilocker, name="connect_digilocker"),
    path("credit/", views.credit_check, name="credit_check"),
    path("raise-ticket/", views.raise_ticket, name="raise_ticket"),
]