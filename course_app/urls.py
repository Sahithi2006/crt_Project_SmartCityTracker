from django.urls import path
from .views import create_course, course_list,course_detail,update_course,delete_course

from .views import (
    create_course,
    course_list,
    course_detail,
    update_course
)
from .views import (
    create_course,
    course_list,
    course_detail,
    update_course,
    delete_course
)
urlpatterns = [
    path('create/', create_course),
    path('list/', course_list),
    path('<int:id>/', course_detail),
    path('update/<int:id>/', update_course),
    path('delete/<int:id>/', delete_course),
]
