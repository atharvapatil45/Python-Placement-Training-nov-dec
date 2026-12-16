from django.contrib import admin
from .models import Member, MembershipPlan


@admin.register(MembershipPlan)
class MembershipPlanAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "duration_months", "price")
    search_fields = ("name",)
    ordering = ("id",)


@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = ("id", "full_name", "email", "phone", "plan", "status", "join_date")
    list_filter = ("status", "plan")
    search_fields = ("full_name", "email", "phone", "plan__name")
    ordering = ("id",)