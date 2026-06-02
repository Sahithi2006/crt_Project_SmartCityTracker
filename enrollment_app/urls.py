from django.urls import path
from .views import enroll_course, my_courses, unenroll_course

urlpatterns = [
    path('enroll/', enroll_course),
    path('my-courses/', my_courses),
    path('unenroll/<int:course_id>/',unenroll_course)
]