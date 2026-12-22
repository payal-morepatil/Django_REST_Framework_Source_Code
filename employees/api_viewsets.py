"""Approach 4: ViewSets and Routers (the approach used most in real projects)."""
from rest_framework import viewsets
from rest_framework.authentication import TokenAuthentication
from rest_framework.decorators import action
from rest_framework.filters import OrderingFilter, SearchFilter
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.response import Response

from .models import Department, Employee
from .serializers import (
    DepartmentSerializer,
    EmployeeDetailSerializer,
    EmployeeSerializer,
)


class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = (
        Employee.objects.select_related("department")
        .prefetch_related("skills")
        .order_by("id")
    )
    serializer_class = EmployeeSerializer
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ["name", "email"]
    ordering_fields = ["name", "salary", "joining_date"]

    def get_queryset(self):
        queryset = super().get_queryset()
        department = self.request.query_params.get("department")
        if department:
            queryset = queryset.filter(department__name__iexact=department)
        return queryset

    def get_serializer_class(self):
        if self.action == "retrieve":
            return EmployeeDetailSerializer
        return EmployeeSerializer

    @action(detail=True, methods=["post"])
    def deactivate(self, request, pk=None):
        employee = self.get_object()
        employee.is_active = False
        employee.save(update_fields=["is_active"])
        return Response(self.get_serializer(employee).data)


class SecureEmployeeViewSet(EmployeeViewSet):
    """Same as EmployeeViewSet, but changing data needs a valid token."""

    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticatedOrReadOnly]


class DepartmentViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Department.objects.order_by("id")
    serializer_class = DepartmentSerializer
