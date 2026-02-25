from django.contrib import admin
from .models import Dashboard
#------------------------
#Dashboard
#-------------------------
@admin.register(Dashboard)
class DashboardAdmin(admin.ModelAdmin):
    list_display = ("name", "user", "credit_score", "kyc_status","active_loan", "created_at")
    list_filter = ("kyc_status",)
    search_fields = ("name", "user__username")
#--------------------------
#Account Information
#---------------------------
from django.contrib import admin
from .models import AccountInformation


@admin.register(AccountInformation)
class AccountInformationAdmin(admin.ModelAdmin):
    list_display = ("account_number", "user", "email", "phone", "member_since")
    search_fields = ("account_number", "email", "phone")
    list_filter = ("member_since",)
#--------------------------
# Track Application
#--------------------------
from django.contrib import admin
from .models import LoanApplicationTracking


@admin.register(LoanApplicationTracking)
class LoanApplicationTrackingAdmin(admin.ModelAdmin):

    list_display = (
        "application_id",
        "user",
        "loan_type",
        "loan_amount",
        "status",
        "applied_on",
    )

    list_filter = ("loan_type", "status", "applied_on")
    search_fields = ("application_id", "user__username")
    ordering = ("-applied_on",)

    fieldsets = (
        ("Application Details", {
            "fields": (
                "application_id",
                "user",
                "loan_type",
                "loan_amount",
                "status",
                "applied_on",
            )
        }),
    )
#---------------------------
#Active loan
#--------------------------
from .models import ActiveLoan
@admin.register(ActiveLoan)
class ActiveLoanAdmin(admin.ModelAdmin):
    list_display = ("user", "loan_type", "loan_amount", "monthly_emi", "applied_on")
    search_fields = ("user__username", "loan_type")
    list_filter = ("loan_type",)