
from django.urls import include, path
from rest_framework.routers import DefaultRouter
from . import views
from .views import MemberViewSet, MembershipPlanViewSet

router = DefaultRouter()
router.register(r"plans", MembershipPlanViewSet)
router.register(r"members", MemberViewSet)

urlpatterns = [
    # DRF REST API routes (under /api/)
    path("", include(router.urls)),

    # HTML template view routes (under /api/members/... or /members/... depending on root urls.py)
    path("members/", views.member_list, name="member-list"),
    path("members/add/", views.member_create, name="member-create"),
    path("members/<int:pk>/", views.member_detail, name="member-detail"),
    path("members/<int:pk>/delete/", views.member_delete, name="member-delete"),
]