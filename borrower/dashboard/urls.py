from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
]
#---------------------------
#  Account Information
#---------------------------
from django.urls import path
from .views import AccountCreateView, AccountListView

urlpatterns = [
    path("create/", AccountCreateView.as_view(), name="create_account"),
    path("list/", AccountListView.as_view(), name="account_list"),
]
#--------------------------
# Track Application
#--------------------------
from django.urls import path
from .views import LoanApplicationTrackingView

urlpatterns = [
    path("track-applications/", LoanApplicationTrackingView.as_view()),
    path("track-applications/<int:pk>/", LoanApplicationTrackingView.as_view()),  # Update specific application
]
#---------------------------
#Active loan
#--------------------------
from django.urls import path
from .views import ActiveLoanView

urlpatterns = [
    path("active-loans/", ActiveLoanView.as_view()),           # List / Create
    path("active-loans/<int:pk>/", ActiveLoanView.as_view()),  # Get / Update specific loan
]