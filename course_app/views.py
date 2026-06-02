from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .serializers import CourseSerializer
from .models import Course



@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_course(request):

    if request.user.role not in ['ADMIN', 'INSTRUCTOR']:

        return Response({
            "error": "Only Admin and Instructor can create courses"
        })

    data = request.data.copy()

    data['instructor'] = request.user.id

    serializer = CourseSerializer(data=data)

    if serializer.is_valid():

        serializer.save()

        return Response(serializer.data)

    return Response(serializer.errors)

@api_view(['GET'])
def course_list(request):

    courses = Course.objects.all()

    serializer = CourseSerializer(
        courses,
        many=True
    )

    return Response(serializer.data)

@api_view(['GET'])
def course_detail(request, id):

    try:
        course = Course.objects.get(id=id)

        serializer = CourseSerializer(course)

        return Response(serializer.data)

    except Course.DoesNotExist:

        return Response({
            "error": "Course Not Found"
        })

@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_course(request, id):

    try:
        course = Course.objects.get(id=id)

        if (
            request.user.role != 'ADMIN'
            and course.instructor != request.user
        ):
            return Response({
                "error": "Permission Denied"
            })

        serializer = CourseSerializer(
            course,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    except Course.DoesNotExist:
        return Response({
            "error": "Course Not Found"
        })

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_course(request, id):

    try:
        course = Course.objects.get(id=id)

        if (
            request.user.role != 'ADMIN'
            and course.instructor != request.user
        ):
            return Response({
                "error": "Permission Denied"
            })

        course.delete()

        return Response({
            "message": "Course Deleted Successfully"
        })

    except Course.DoesNotExist:

        return Response({
            "error": "Course Not Found"
        })







