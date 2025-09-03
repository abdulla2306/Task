from django.db import models
import uuid

class Student(models.Model):
    id = models.AutoField(primary_key=True)
    parents_phone = models.CharField(max_length=255)
    user_id = models.UUIDField(default=uuid.uuid4, editable=False)
    address = models.CharField(max_length=255)
    birth_date = models.DateField()
    image = models.ImageField(upload_to="students/")

    def __str__(self):
        return f"Student {self.id}"
