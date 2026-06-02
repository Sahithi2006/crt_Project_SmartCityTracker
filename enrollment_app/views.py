from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Enrollment
from .serializers import EnrollmentSerializer
from course_app.serializers import CourseSerializer


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def enroll_course(request):

    if request.user.role != 'STUDENT':

        return Response({
            "error": "Only Students Can Enroll"
        })

    course_id = request.data.get('course')

    already_enrolled = Enrollment.objects.filter(
        student=request.user,
        course_id=course_id
    ).exists()

    if already_enrolled:

        return Response({
            "error": "Already Enrolled"
        })

    enrollment = Enrollment.objects.create(
        student=request.user,
        course_id=course_id
    )

    serializer = EnrollmentSerializer(enrollment)

    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def my_courses(request):

    enrollments = Enrollment.objects.filter(
        student=request.user
    )

    courses = []

    for enrollment in enrollments:
        courses.append(enrollment.course)

    serializer = CourseSerializer(
        courses,
        many=True
    )

    return Response(serializer.data)

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def unenroll_course(request, course_id):

    try:

        enrollment = Enrollment.objects.get(
            student=request.user,
            course_id=course_id
        )

        enrollment.delete()

        return Response({
            "message": "Unenrolled Successfully"
        })

    except Enrollment.DoesNotExist:

        return Response({
            "error": "Enrollment Not Found"
        })


