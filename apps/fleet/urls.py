from django.urls import path
from apps.fleet.views import (
    DashboardView,
    MachineDetailView,
    api_ktg_history,
    api_repairs_history,
    update_engine_hours,
    export_repairs_excel,
    export_ktg_results_excel,
    export_engine_hours_excel,
)

app_name = "fleet"

urlpatterns = [
    path("dashboard/", DashboardView.as_view(), name="dashboard"),
    path("machine/<int:pk>/", MachineDetailView.as_view(), name="machine_detail"),
    path("machine/<int:pk>/export/repairs/", export_repairs_excel, name="export_repairs"),
    path("machine/<int:pk>/export/ktg/", export_ktg_results_excel, name="export_ktg"),
    path("machine/<int:pk>/export/engine-hours/", export_engine_hours_excel, name="export_engine_hours"),
    path("machine/<int:pk>/api/ktg/", api_ktg_history, name="api_ktg"),
    path("machine/<int:pk>/api/repairs/", api_repairs_history, name="api_repairs"),
    path("machine/<int:pk>/engine-hours/", update_engine_hours, name="update_engine_hours"),
]