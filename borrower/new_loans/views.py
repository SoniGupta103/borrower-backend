from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import PersonalLoanSerializer
#----------------------------
#Personal Loan
#----------------------------
class PersonalLoanApplyView(APIView):

    def post(self, request):
        serializer = PersonalLoanSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Application Submitted Successfully"})

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#----------------------------
#Business Loan
#----------------------------
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import BusinessLoanSerializer


class BusinessLoanApplyView(APIView):

    def post(self, request):
        serializer = BusinessLoanSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Business Loan Application Submitted"})

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#-------------------------
# Education laon
#-------------------------
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import EducationLoanSerializer


class EducationLoanApplyView(APIView):

    def post(self, request):
        serializer = EducationLoanSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {"message": "Education Loan Application Submitted Successfully"},
                status=status.HTTP_201_CREATED
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#----------------------------
# Consumer Durable Loan
#-----------------------------
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import ConsumerDurableLoanSerializer


class ConsumerDurableLoanApplyView(APIView):

    def post(self, request):
        serializer = ConsumerDurableLoanSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {"message": "Consumer Durable Loan Application Submitted Successfully"},
                status=status.HTTP_201_CREATED
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#------------------------
#Gold Loan
#--------------------------
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import GoldLoanSerializer


class GoldLoanApplyView(APIView):

    def post(self, request):
        serializer = GoldLoanSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {"message": "Gold Loan Application Submitted Successfully"},
                status=status.HTTP_201_CREATED
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#---------------------------------
#Loan Against Property
#---------------------------------
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import LoanAgainstPropertySerializer


class LoanAgainstPropertyApplyView(APIView):

    def post(self, request):
        serializer = LoanAgainstPropertySerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {"message": "Loan Against Property Application Submitted Successfully"},
                status=status.HTTP_201_CREATED
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#---------------------------
# Vehicle laon
#---------------------------
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import VehicleLoanSerializer


class VehicleLoanApplyView(APIView):

    def post(self, request):
        serializer = VehicleLoanSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {"message": "Vehicle Loan Application Submitted Successfully"},
                status=status.HTTP_201_CREATED
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#------------------------------
# Loan Against Securities
#--------------------------------
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import LoanAgainstSecuritiesSerializer


class LoanAgainstSecuritiesApplyView(APIView):

    def post(self, request):
        serializer = LoanAgainstSecuritiesSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {"message": "Loan Against Securities Application Submitted Successfully"},
                status=status.HTTP_201_CREATED
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#-------------------------------------
# Supply Chain Financing
#------------------------------------
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import SupplyChainFinancingSerializer


class SupplyChainFinancingApplyView(APIView):

    def post(self, request):
        serializer = SupplyChainFinancingSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {"message": "Supply Chain Financing Application Submitted Successfully"},
                status=status.HTTP_201_CREATED
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
