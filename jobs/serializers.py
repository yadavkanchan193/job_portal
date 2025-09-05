from rest_framework import serializers
from .models import JobPost, Applicant


# Serializer for creating/listing job posts
class CreateJobPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobPost
        fields = "__all__"


# Serializer for job summary (with applicant count)
class JobListSerializer(serializers.ModelSerializer):
    applicant_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = JobPost
        fields = ["id", "title", "location", "posted_by", "created_at", "applicant_count"]


# Serializer for applying to a job
class ApplicantApplySerializer(serializers.ModelSerializer):
    class Meta:
        model = Applicant
        fields = "__all__"
