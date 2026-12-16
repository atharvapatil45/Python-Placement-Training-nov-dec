from django.db import migrations


def seed_membership_plans(apps, schema_editor):
    MembershipPlan = apps.get_model("membershipsApi", "MembershipPlan")

    plans = [
        {
            "name": "With Trainer",
            "duration_months": 3,
            "price": "4500.00",
        },
        {
            "name": "Without Trainer",
            "duration_months": 3,
            "price": "2500.00",
        },
        {
            "name": "Cardio Only",
            "duration_months": 1,
            "price": "1200.00",
        },
    ]

    for plan in plans:
        MembershipPlan.objects.get_or_create(
            name=plan["name"],
            defaults={
                "duration_months": plan["duration_months"],
                "price": plan["price"],
            },
        )


def unseed_membership_plans(apps, schema_editor):
    MembershipPlan = apps.get_model("membershipsApi", "MembershipPlan")
    MembershipPlan.objects.filter(
        name__in=["With Trainer", "Without Trainer", "Cardio Only"]
    ).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("membershipsApi", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_membership_plans, reverse_code=unseed_membership_plans),
    ]