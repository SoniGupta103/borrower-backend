#----------------------
#Dashboard
#-----------------------
from django.shortcuts import render
from .models import Dashboard

def dashboard_home(request):
    data = Dashboard.objects.all()
    return render(request, "dashboard/home.html", {"data": data})
from django.http import HttpResponse

def home(request):
    return HttpResponse("Dashboard Working ✅")
#--------------------------
#Account Information
#---------------------------
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from .models import AccountInformation
from .serializers import AccountInformationSerializer


class AccountCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = AccountInformationSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AccountListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        accounts = AccountInformation.objects.filter(user=request.user)
        serializer = AccountInformationSerializer(accounts, many=True)
        return Response(serializer.data)
#--------------------------
# Track Application
#--------------------------
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import LoanApplicationTracking
from .serializers import LoanApplicationTrackingSerializer
class LoanApplicationTrackingView(APIView):
    def get(self, request, user_id=None):
        if user_id:
            applications = LoanApplicationTracking.objects.filter(user_id=user_id)
        else:
            applications = LoanApplicationTracking.objects.all()
        serializer = LoanApplicationTrackingSerializer(applications, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    def post(self, request):
        serializer = LoanApplicationTrackingSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Application tracking created successfully"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    def patch(self, request, pk=None):
        try:
            application = LoanApplicationTracking.objects.get(pk=pk)
        except LoanApplicationTracking.DoesNotExist:
            return Response({"error": "Application not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = LoanApplicationTrackingSerializer(application, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Application updated successfully"}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#---------------------------
#Active loan
#----------------------------
from .models import ActiveLoan
from .serializers import ActiveLoanSerializer
class ActiveLoanView(APIView):
    def get(self, request, user_id=None):
        if user_id:
            loans = ActiveLoan.objects.filter(user_id=user_id)
        else:
            loans = ActiveLoan.objects.all()
        serializer = ActiveLoanSerializer(loans, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    def post(self, request):
        serializer = ActiveLoanSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Active loan created successfully"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)