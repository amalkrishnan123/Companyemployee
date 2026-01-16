from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth.models import User
from rest_framework_simplejwt.tokens import RefreshToken
from .models import Employee 


class EmployeeGetTest(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(username="testuser",password="test123")
        refresh = RefreshToken.for_user(self.user)
        self.token = str(refresh.access_token)
        self.client.credentials(
            HTTP_AUTHORIZATION='Bearer ' + self.token
        )
        self.employee = Employee.objects.create(
            name="Vinu",
            email="vinu@test.com",
            department="IT",
            role="Senior Developer"
        )

    def test_get_single_employee(self):
        response = self.client.get(f"/api/employees/{self.employee.id}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["name"], "Vinu")
        self.assertEqual(response.data["email"], "vinu@test.com")
