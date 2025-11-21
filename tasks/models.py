from django.db import models
from django.db import models
from django.db import models

class Task(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    completed = models.BooleanField(default=False)

    def str(self):
        return self.title

# Create your models here.
# Create your models here.
