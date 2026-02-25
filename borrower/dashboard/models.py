from django.db import models
from django.contrib.auth.models import User
#------------------------
#Dashboard
#------------------------
class Dashboard(models.Model):
    KYC_STATUS = [
        ("verified", "Verified"),
        ("unverified", "Unverified"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    credit_score = models.PositiveIntegerField()
    kyc_status = models.CharField(max_length=20, choices=KYC_STATUS, default="unverified")
    active_loan = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.kyc_status}"
#--------------------------
#Account Information
#---------------------------
from django.db import models
from django.contrib.auth.models import User


class AccountInformation(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="accounts")
    account_number = models.CharField(max_length=20, unique=True)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    member_since =  models.DateField()

    def __str__(self):
        return f"{self.account_number} - {self.user.username}"
#--------------------------
# Track Application
#--------------------------
from django.db import models
from django.contrib.auth.models import User

LOAN_TYPES = [
    ("personal", "Personal Loan"),
    ("business", "Business Loan"),
    ("education", "Education Loan"),
    ("consumer_durable", "Consumer Durable Loan"),
    ("gold", "Gold Loan"),
    ("lap", "Loan Against Property"),
    ("vehicle", "Vehicle Loan"),
    ("las", "Loan Against Securities"),
    ("scf", "Supply Chain Financing"),
]

APPLICATION_STATUS = [
    ("submitted", "Submitted"),
    ("under_verification", "Under Verification"),
    ("documents_review", "Documents Review"),
    ("credit_review", "Credit Review"),
    ("final_decision", "Final Decision"),
]

class LoanApplicationTracking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="applications")
    application_id = models.CharField(max_length=20, unique=True)
    loan_type = models.CharField(max_length=30, choices=LOAN_TYPES)
    loan_amount = models.DecimalField(max_digits=12, decimal_places=2)
    applied_on = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=30, choices=APPLICATION_STATUS, default="submitted")
    

    def __str__(self):
        return f"{self.application_id} - {self.loan_type} - {self.user.username}"
#---------------------------
#Active loan
#----------------------------
LOAN_TYPES = [
    ("personal", "Personal Loan"),
    ("business", "Business Loan"),
    ("education", "Education Loan"),
    ("consumer_durable", "Consumer Durable Loan"),
    ("gold", "Gold Loan"),
    ("lap", "Loan Against Property"),
    ("vehicle", "Vehicle Loan"),
    ("las", "Loan Against Securities"),
    ("scf", "Supply Chain Financing"),
]
class ActiveLoan(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="active_loans")
    loan_type = models.CharField(max_length=30, choices=LOAN_TYPES)
    loan_amount = models.DecimalField(max_digits=12, decimal_places=2)
    monthly_emi = models.DecimalField(max_digits=12, decimal_places=2)
    applied_on = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.user.username} - {self.loan_type} - {self.loan_amount}"