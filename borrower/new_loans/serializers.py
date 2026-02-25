from rest_framework import serializers
from .models import PersonalLoanApplication
#----------------------------
#Personal Loan
#----------------------------
class PersonalLoanSerializer(serializers.ModelSerializer):
    class Meta:
        model = PersonalLoanApplication
        fields = "__all__"
#----------------------------
#Business Loan
#----------------------------
from rest_framework import serializers
from .models import BusinessLoanApplication


class BusinessLoanSerializer(serializers.ModelSerializer):
    class Meta:
        model = BusinessLoanApplication
        fields = "__all__"
#------------------------
# Education Loan
#-------------------------
from rest_framework import serializers
from .models import EducationLoanApplication


class EducationLoanSerializer(serializers.ModelSerializer):
    class Meta:
        model = EducationLoanApplication
        fields = "__all__"
#-------------------------
#Consumer durable Loan
#-------------------------
from rest_framework import serializers
from .models import ConsumerDurableLoanApplication


class ConsumerDurableLoanSerializer(serializers.ModelSerializer):
    class Meta:
        model = ConsumerDurableLoanApplication
        fields = "__all__"
#------------------------
#Gold Loan
#--------------------------
from rest_framework import serializers
from .models import GoldLoanApplication


class GoldLoanSerializer(serializers.ModelSerializer):
    class Meta:
        model = GoldLoanApplication
        fields = "__all__"
#---------------------------------
#Loan Against Property
#---------------------------------
from rest_framework import serializers
from .models import LoanAgainstPropertyApplication


class LoanAgainstPropertySerializer(serializers.ModelSerializer):
    class Meta:
        model = LoanAgainstPropertyApplication
        fields = "__all__"
#---------------------------
# Vehicle loan
#----------------------------
from rest_framework import serializers
from .models import VehicleLoanApplication


class VehicleLoanSerializer(serializers.ModelSerializer):
    class Meta:
        model = VehicleLoanApplication
        fields = "__all__"
#------------------------------
# Loan Against Securities
#--------------------------------
from rest_framework import serializers
from .models import LoanAgainstSecuritiesApplication


class LoanAgainstSecuritiesSerializer(serializers.ModelSerializer):
    class Meta:
        model = LoanAgainstSecuritiesApplication
        fields = "__all__"
#-------------------------------------
# Supply Chain Financing
#------------------------------------
from rest_framework import serializers
from .models import SupplyChainFinancingApplication


class SupplyChainFinancingSerializer(serializers.ModelSerializer):
    class Meta:
        model = SupplyChainFinancingApplication
        fields = "__all__"
