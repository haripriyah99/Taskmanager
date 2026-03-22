

# Register your models here.
from django.contrib import admin
from .models import Task
# Register your models here.
class Taskadmin(admin.ModelAdmin):
    list_display = ('title',)

admin.site.register(Task,Taskadmin)
