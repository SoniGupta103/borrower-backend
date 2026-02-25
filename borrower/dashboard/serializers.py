from rest_framework import serializers
from .models import Dashboard
#---------------------------
#Dashboard
#---------------------------
class DashboardSerializer(serializers.ModelSerializer):
    kyc_status_display = serializers.CharField(
        source='get_kyc_status_display',
        read_only=True
    )

    class Meta:
        model = Dashboard
        fields = [
            'id',
            'user',
            'name',
            'credit_score',
            'kyc_status',
            'kyc_status_display',
            'active_loan',
            'created_at'
        ]
        read_only_fields = ['id', 'created_at', 'user']

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)
#--------------------------
#Account Information
#---------------------------
from rest_framework import serializers
from .models import AccountInformation


class AccountInformationSerializer(serializers.ModelSerializer):
    class Meta:
        model = AccountInformation
        fields = "__all__"
        read_only_fields = ["member_since", "user"]
#--------------------------
# Track Application
#--------------------------
from rest_framework import serializers
from .models import LoanApplicationTracking
class LoanApplicationTrackingSerializer(serializers.ModelSerializer):
    applied_on = serializers.DateTimeField(format="%d-%m-%Y %H:%M:%S", required=False)
    class Meta:
        model = LoanApplicationTracking
        fields = "__all__"
#---------------------------
#Active loan
#--------------------------
from .models import ActiveLoan
class ActiveLoanSerializer(serializers.ModelSerializer):
    class Meta:
        model = ActiveLoan
        fields = "__all__"