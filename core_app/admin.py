from django.contrib import admin
from .models import Teacher, ActivityCategory, ActivityRecord, Department

admin.site.register(Teacher)
admin.site.register(ActivityCategory)
admin.site.register(ActivityRecord)
admin.site.register(Department)