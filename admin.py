from django.contrib import admin
from .models import LearningPath, Topic, Progress

admin.site.register(LearningPath)
admin.site.register(Topic)
admin.site.register(Progress)