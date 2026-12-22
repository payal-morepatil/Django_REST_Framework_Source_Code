from django.urls import include, path
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework.routers import DefaultRouter

from . import api_cbv, api_fbv, api_generic
from .api_viewsets import DepartmentViewSet, EmployeeViewSet, SecureEmployeeViewSet

router = DefaultRouter()
router.register("employees", EmployeeViewSet, basename="employee")
router.register("secure-employees", SecureEmployeeViewSet, basename="secure-employee")
router.register("departments", DepartmentViewSet, basename="department")

urlpatterns = [
    # Approach 1: function-based views
    path("fbv/employees/", api_fbv.employee_list, name="fbv-employee-list"),
    path("fbv/employees/<int:pk>/", api_fbv.employee_detail, name="fbv-employee-detail"),
    # Approach 2: APIView
    path("cbv/employees/", api_cbv.EmployeeListAPIView.as_view(), name="cbv-employee-list"),
    path(
        "cbv/employees/<int:pk>/",
        api_cbv.EmployeeDetailAPIView.as_view(),
        name="cbv-employee-detail",
    ),
    # Approach 3: generic views
    path(
        "generic/employees/",
        api_generic.EmployeeListCreateView.as_view(),
        name="generic-employee-list",
    ),
    path(
        "generic/employees/<int:pk>/",
        api_generic.EmployeeRetrieveUpdateDestroyView.as_view(),
        name="generic-employee-detail",
    ),
    # Token login: POST username and password, receive a token
    path("auth/token/", obtain_auth_token, name="api-token"),
    # Approach 4: ViewSets and router (also creates the /api/ root page)
    path("", include(router.urls)),
]
