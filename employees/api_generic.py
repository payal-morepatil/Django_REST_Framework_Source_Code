"""Approach 3: generic views. DRF supplies get, post, put, patch and delete."""
from rest_framework import generics

from .models import Employee
from .serializers import EmployeeSerializer


class EmployeeListCreateView(generics.ListCreateAPIView):
    queryset = Employee.objects.select_related("department").order_by("id")
    serializer_class = EmployeeSerializer


class EmployeeRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Employee.objects.select_related("department").order_by("id")
    serializer_class = EmployeeSerializer
