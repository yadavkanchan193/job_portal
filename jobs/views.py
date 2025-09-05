from rest_framework import generics, status
from rest_framework.response import Response
from django.db.models import Count
from .models import JobPost, Applicant
from .serializers import CreateJobPostSerializer, ApplicantApplySerializer, JobListSerializer
from django.utils.timezone import localdate


# Create Job Post
class JobCreate(generics.ListCreateAPIView):
    queryset = JobPost.objects.all()
    serializer_class = CreateJobPostSerializer


# Apply for a Job with rate limiting
class ApplyJob(generics.CreateAPIView):
    queryset = Applicant.objects.all()
    serializer_class = ApplicantApplySerializer

    def create(self, request, *args, **kwargs):
        email = request.data.get("email")
        job_id = request.data.get("applied_job")

        today = localdate()

        # Duplicate application to same job
        if Applicant.objects.filter(email=email, applied_job=job_id).exists():
            return Response(
                {"error": "You have already applied to this job."},
                status=status.HTTP_400_BAD_REQUEST)

        # Count distinct jobs applied today by email
        jobs_today_count = Applicant.objects.filter(email=email, applied_at__date=today).values("applied_job").distinct().count()

        if jobs_today_count >= 3:
            return Response(
                {"error": "You can only apply to 3 jobs per day."},
                status=status.HTTP_400_BAD_REQUEST)

        # Proceed with apply
        return super().create(request, *args, **kwargs)


# List Jobs with applicant count sorted by most applied
class ListJobsData(generics.ListAPIView):
    queryset = JobPost.objects.annotate(applicant_count=Count("applicants")).order_by("-applicant_count")
    serializer_class = JobListSerializer
