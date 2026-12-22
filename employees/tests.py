from decimal import Decimal

from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase

from .models import Department, Employee


class EmployeeAPITests(APITestCase):
    def setUp(self):
        self.it = Department.objects.create(name="IT")
        self.rahul = Employee.objects.create(
            name="Rahul",
            email="rahul@example.com",
            department=self.it,
            salary=Decimal("50000"),
        )
        self.payload = {
            "name": "Neha",
            "email": "neha@example.com",
            "department": self.it.id,
            "salary": "60000",
        }

    def test_list_employees(self):
        response = self.client.get(reverse("employee-list"))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 1)

    def test_create_employee(self):
        response = self.client.post(reverse("employee-list"), self.payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(Employee.objects.filter(email="neha@example.com").exists())

    def test_invalid_salary_rejected(self):
        self.payload["salary"] = "-5"
        response = self.client.post(reverse("employee-list"), self.payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("salary", response.data)

    def test_deactivate_action(self):
        url = reverse("employee-deactivate", args=[self.rahul.id])
        response = self.client.post(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.rahul.refresh_from_db()
        self.assertFalse(self.rahul.is_active)

    def test_secure_post_requires_token(self):
        response = self.client.post(
            reverse("secure-employee-list"), self.payload, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_secure_post_with_token(self):
        user = get_user_model().objects.create_user("trainer", password="pass12345")
        token = Token.objects.create(user=user)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")
        response = self.client.post(
            reverse("secure-employee-list"), self.payload, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
