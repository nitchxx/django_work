
from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):

    list_display = ('id', 'name', 'student_class', 'age')

    search_fields = ('name',)

    list_filter = ('student_class',)
