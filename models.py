from django.db import models
from django.contrib.auth.models import User


class LearningPath(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.title


class Topic(models.Model):
    learning_path = models.ForeignKey(LearningPath, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    description = models.TextField()
    resource = models.URLField()
    practice = models.TextField()
    order = models.PositiveIntegerField()

    def __str__(self):
        return self.title


class Progress(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)
    completed = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user.username} - {self.topic.title}"