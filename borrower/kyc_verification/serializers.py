from rest_framework import serializers
from .models import VerificationStatus


class VerificationStatusSerializer(serializers.ModelSerializer):

    class Meta:
        model = VerificationStatus
        fields = "__all__"
        read_only_fields = ("user", "created_at", "updated_at")
#----------------------
# Kyc verification
#----------------------