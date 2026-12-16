from rest_framework import serializers
from .models import Member, MembershipPlan


class MembershipPlanSerializer(serializers.ModelSerializer):
    class Meta:
        model = MembershipPlan
        fields = ["id", "name", "duration_months", "price"]


class MemberSerializer(serializers.ModelSerializer):
    class Meta:
        model = Member
        fields = ["id", "full_name", "email", "phone", "plan", "join_date", "status"]
        read_only_fields = ["join_date"]