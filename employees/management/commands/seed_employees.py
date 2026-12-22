from django.core.management.base import BaseCommand
from django.db import transaction

from employees.models import Department, Employee, EmployeeProfile, Skill


class Command(BaseCommand):
    help = "Create sample employee records without duplicating emails."

    @transaction.atomic
    def handle(self, *args, **options):
        python, _ = Skill.objects.get_or_create(name="Python")
        for name, dept, salary, active in [
            ("Rahul", "IT", 50000, True),
            ("Priya", "HR", 45000, True),
            ("Amit", "Finance", 55000, False),
        ]:
            department, _ = Department.objects.get_or_create(name=dept)
            employee, _ = Employee.objects.get_or_create(
                email=f"{name.lower()}@example.com",
                defaults={
                    "name": name,
                    "department": department,
                    "salary": salary,
                    "is_active": active,
                },
            )
            EmployeeProfile.objects.get_or_create(employee=employee)
            if dept == "IT":
                employee.skills.add(python)
        self.stdout.write(self.style.SUCCESS("Sample employees are ready."))
