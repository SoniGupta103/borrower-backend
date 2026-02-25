from django.urls import path
from .views import (
    PersonalLoanApplyView,
    BusinessLoanApplyView,
    EducationLoanApplyView,
    ConsumerDurableLoanApplyView,
    GoldLoanApplyView,
    LoanAgainstPropertyApplyView,
    VehicleLoanApplyView,
    LoanAgainstSecuritiesApplyView,
    SupplyChainFinancingApplyView
)

urlpatterns = [
    path("apply-personal-loan/", PersonalLoanApplyView.as_view()),
    path("apply-business-loan/", BusinessLoanApplyView.as_view()),
    path("apply-education-loan/", EducationLoanApplyView.as_view()),
    path("apply-consumer-durable-loan/", ConsumerDurableLoanApplyView.as_view()),
    path("apply-gold-loan/", GoldLoanApplyView.as_view()),
    path("apply-loan-against-property/", LoanAgainstPropertyApplyView.as_view()),
    path("apply-vehicle-loan/", VehicleLoanApplyView.as_view()),
    path("apply-loan-against-securities/", LoanAgainstSecuritiesApplyView.as_view()),
    path("apply-scf-loan/", SupplyChainFinancingApplyView.as_view()),
]
