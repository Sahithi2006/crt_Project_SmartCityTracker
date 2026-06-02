from django.db import models

# Create your models here.
from django.db import models

from course_app.models import Course
from authentication_app.models import User


class Assignment(models.Model):

    title = models.CharField(
        max_length=200
    )

    description = models.TextField()

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE
    )

    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    due_date = models.DateField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.title
