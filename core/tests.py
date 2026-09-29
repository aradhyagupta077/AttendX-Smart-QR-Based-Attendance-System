from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APITestCase
from organizations.models import Company, RoleAssignment

class HealthAPITest(APITestCase):
    def test_health_endpoint(self):
        response = self.client.get("/api/health/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        data = response.json()

        self.assertEqual(data["status"], "success")
        self.assertEqual(data["database"], "connected")


class AuthenticationAPITest(APITestCase):
    def setUp(self):
        User = get_user_model()

        self.user = User.objects.create_user(
            email="testuser@example.com",
            password="StrongTestPassword123"
        )

    def test_me_endpoint_requires_authentication(self):
        response = self.client.get("/api/auth/me/")

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_user_can_login_and_access_profile(self):
        login_response = self.client.post(
            "/api/auth/token/",
            {
                "email": "testuser@example.com",
                "password": "StrongTestPassword123"
            },
            format="json"
        )

        self.assertEqual(
            login_response.status_code,
            status.HTTP_200_OK
        )

        self.assertIn("access", login_response.data)
        self.assertIn("refresh", login_response.data)

        access_token = login_response.data["access"]

        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {access_token}"
        )

        profile_response = self.client.get("/api/auth/me/")

        self.assertEqual(
            profile_response.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(
            profile_response.data["email"],
            "testuser@example.com"
        )

class OrganizationSecurityAPITest(APITestCase):
    def setUp(self):
        User = get_user_model()

        self.user = User.objects.create_user(
            email="regularuser@example.com",
            password="StrongTestPassword123"
        )

    def test_organization_endpoint_requires_authentication(self):
        response = self.client.get(
            "/api/organizations/companies/"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_401_UNAUTHORIZED
        )

    def test_user_without_organization_role_is_denied(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.get(
            "/api/organizations/companies/"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_403_FORBIDDEN
        )

class CompanyAdminAccessTest(APITestCase):
    def setUp(self):
        User = get_user_model()

        self.user = User.objects.create_user(
            email="companyadmin@example.com",
            password="StrongTestPassword123"
        )

        self.company = Company.objects.create(
            name="Test Company",
            code="TEST"
        )

        RoleAssignment.objects.create(
            user=self.user,
            role="COMPANY_ADMIN",
            company=self.company,
            is_active=True
        )

    def test_company_admin_can_view_companies(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.get(
            "/api/organizations/companies/"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["code"], "TEST")

class APIDocumentationTest(APITestCase):
    def test_openapi_schema_endpoint(self):
        response = self.client.get("/api/schema/")

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertIn(
            b"openapi",
            response.content
        )
