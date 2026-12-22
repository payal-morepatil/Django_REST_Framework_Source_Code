"""Approach 1: function-based API views with @api_view."""
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Employee
from .serializers import EmployeeSerializer


@api_view(["GET", "POST"])
def employee_list(request):
    if request.method == "GET":
        employees = Employee.objects.select_related("department").order_by("id")
        serializer = EmployeeSerializer(employees, many=True)
        return Response(serializer.data)

    serializer = EmployeeSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET", "PUT", "PATCH", "DELETE"])
def employee_detail(request, pk):
    try:
        employee = Employee.objects.get(pk=pk)
    except Employee.DoesNotExist:
        return Response(
            {"detail": "Employee not found."}, status=status.HTTP_404_NOT_FOUND
        )

    if request.method == "GET":
        return Response(EmployeeSerializer(employee).data)

    if request.method in ("PUT", "PATCH"):
        serializer = EmployeeSerializer(
            employee, data=request.data, partial=(request.method == "PATCH")
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    employee.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)
