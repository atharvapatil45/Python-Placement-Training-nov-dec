
from django.shortcuts import get_object_or_404, redirect, render
from rest_framework import viewsets
from .forms import MemberForm
from .models import Member, MembershipPlan
from .serializers import MemberSerializer, MembershipPlanSerializer


# --- DRF API ViewSets ---

class MembershipPlanViewSet(viewsets.ModelViewSet):
    queryset = MembershipPlan.objects.all()
    serializer_class = MembershipPlanSerializer


class MemberViewSet(viewsets.ModelViewSet):
    queryset = Member.objects.all()
    serializer_class = MemberSerializer


# --- HTML Template View Functions ---

def member_list(request):
    members = Member.objects.select_related("plan").all()
    return render(request, "membershipsApi/member_list.html", {"members": members})


def member_create(request):
    if request.method == "POST":
        form = MemberForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("member-list")
    else:
        form = MemberForm()

    return render(request, "membershipsApi/member_form.html", {"form": form})


def member_detail(request, pk):
    member = get_object_or_404(Member.objects.select_related("plan"), pk=pk)
    return render(request, "membershipsApi/member_detail.html", {"member": member})


def member_delete(request, pk):
    member = get_object_or_404(Member, pk=pk)
    if request.method == "POST":
        member.delete()
        return redirect("member-list")

    return render(request, "membershipsApi/member_confirm_delete.html", {"member": member})