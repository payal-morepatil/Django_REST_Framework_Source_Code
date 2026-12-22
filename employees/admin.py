from django.contrib import admin

from .models import Department, Employee, EmployeeProfile, Skill


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "department", "salary", "is_active")
    search_fields = ("name", "email")
    list_filter = ("department", "is_active")


admin.site.register(Department)
admin.site.register(Skill)
admin.site.register(EmployeeProfile)
