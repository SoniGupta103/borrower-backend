from rest_framework import generics, permissions
from .models import VerificationStatus
from .serializers import VerificationStatusSerializer


# Create or Get Verification Status for Logged-in User
class VerificationStatusView(generics.RetrieveUpdateAPIView):
    serializer_class = VerificationStatusSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        obj, created = VerificationStatus.objects.get_or_create(
            user=self.request.user
        )
        return obj
#----------------------
# Kyc verification
#----------------------
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import KYCVerification


# 🔹 KYC Status Page
@login_required
def kyc_status(request):
    kyc, created = KYCVerification.objects.get_or_create(user=request.user)
    return render(request, "kyc/status.html", {"kyc": kyc})


# 🔹 Aadhar Verification
@login_required
def verify_aadhar(request):

    kyc, created = KYCVerification.objects.get_or_create(user=request.user)

    if request.method == "POST":

        aadhar_number = request.POST.get("aadhar_number")
        aadhar_file = request.FILES.get("aadhar_file")

        if not aadhar_number or not aadhar_file:
            messages.error(request, "Aadhar number and file required")
            return redirect("verify_aadhar")

        kyc.aadhar_number = aadhar_number
        kyc.aadhar_file = aadhar_file
        kyc.aadhar_status = "verified"
        kyc.save()

        messages.success(request, "Aadhar Verified Successfully")
        return redirect("kyc_status")

    return render(request, "kyc/aadhar.html", {"kyc": kyc})


# 🔹 PAN Verification
@login_required
def verify_pan(request):

    kyc, created = KYCVerification.objects.get_or_create(user=request.user)

    if request.method == "POST":

        pan_number = request.POST.get("pan_number")
        pan_file = request.FILES.get("pan_file")

        if not pan_number or not pan_file:
            messages.error(request, "PAN number and file required")
            return redirect("verify_pan")

        kyc.pan_number = pan_number
        kyc.pan_file = pan_file
        kyc.pan_status = "verified"
        kyc.save()

        messages.success(request, "PAN Verified Successfully")
        return redirect("kyc_status")

    return render(request, "kyc/pan.html", {"kyc": kyc})


# 🔹 DigiLocker Connect
@login_required
def connect_digilocker(request):

    kyc, created = KYCVerification.objects.get_or_create(user=request.user)

    if request.method == "POST":

        mobile = request.POST.get("mobile")

        # Basic validation
        if not mobile or len(mobile) != 10:
            messages.error(request, "Enter valid 10 digit mobile number")
            return redirect("connect_digilocker")

        kyc.digilocker_mobile = mobile
        kyc.digilocker_status = "pending"
        kyc.save()

        messages.success(request, "DigiLocker Request Submitted")
        return redirect("kyc_status")

    return render(request, "kyc/connect_digilocker.html", {"kyc": kyc})


# 🔹 Credit Score Check
@login_required
def credit_check(request):

    kyc, created = KYCVerification.objects.get_or_create(user=request.user)

    # Check all KYC completed
    if not kyc.kyc_completed():
        messages.error(request, "Complete all KYC steps first")
        return redirect("kyc_status")

    # Dummy Credit Score Logic
    if not kyc.credit_score:
        kyc.credit_score = 780
        kyc.credit_status = "verified"
        kyc.save()

    return render(request, "kyc/credit.html", {"kyc": kyc})
#-------------------------------
# Help & Support
#--------------------------------
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import SupportTicket


@login_required
def raise_ticket(request):

    if request.method == "POST":

        category = request.POST.get("category")
        description = request.POST.get("description")

        SupportTicket.objects.create(
            user=request.user,
            category=category,
            description=description
        )

        messages.success(request, "Ticket Submitted Successfully")
        return redirect("raise_ticket")

    return render(request, "support/raise_ticket.html")
