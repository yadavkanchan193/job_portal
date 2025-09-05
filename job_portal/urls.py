from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse

def api_home(request):
    return JsonResponse({"message": "Welcome to Job Portal API", "endpoints": [
        "/jobs/create_job/",
        "/jobs/apply_job/",
        "/jobs/list_jobdata/"
    ]})

urlpatterns = [
    path("", api_home),                     # Root path handler
    path("admin/", admin.site.urls),
    path("jobs/", include("jobs.urls")),
]
