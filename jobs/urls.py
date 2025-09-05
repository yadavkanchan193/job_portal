from django.urls import path
from .views import *

urlpatterns = [
    path("create_job/", JobCreate.as_view(), name="create_job"),
    path("apply_job/", ApplyJob.as_view(), name="apply_job"),
    path("list_jobdata/", ListJobsData.as_view(), name="jobs_data"),
]
