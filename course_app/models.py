from django.db import models

# Create your models here.
from django.db import models
from authentication_app.models import User


class Course(models.Model):

    title = models.CharField(max_length=200)

    description = models.TextField()

    instructor = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.title

