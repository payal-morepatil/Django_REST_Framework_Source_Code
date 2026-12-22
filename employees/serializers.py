from rest_framework import serializers

from .models import Department, Employee, Skill


class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = ["id", "name"]


class SkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        fields = ["id", "name"]


class EmployeeSerializer(serializers.ModelSerializer):
    # Read-only field that shows the department name instead of only its id.
    department_name = serializers.CharField(source="department.name", read_only=True)

    class Meta:
        model = Employee
        fields = [
            "id",
            "name",
            "email",
            "department",
            "department_name",
            "salary",
            "is_active",
            "joining_date",
            "skills",
        ]

    def validate_salary(self, value):
        if value <= 0:
            raise serializers.ValidationError("Salary must be greater than zero.")
        return value


class EmployeeDetailSerializer(EmployeeSerializer):
    # Nested serializer: shows full skill objects instead of only ids.
    skills = SkillSerializer(many=True, read_only=True)
