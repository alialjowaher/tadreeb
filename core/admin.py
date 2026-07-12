from django.contrib import admin

# Register your models here.
from .models import *


class AdminDepartment(admin.ModelAdmin):
    list_display = ['name','code']
    list_filter = ['code']
    search_fields = ['name','code']


class AdminMajor(admin.ModelAdmin):
    list_display = ['name','required_credits','department','is_active']
    list_filter = ['is_active','department']
    search_fields = ['name']


class AdminStudentProfile(admin.ModelAdmin):
    list_display = ['user','student_id','major__name']
    list_filter = ['major']
    search_fields = ['user','major','student_id']


class EnrolledStudentsInline(admin.TabularInline):
    model = Course.enrolled_students.through
    extra = 1
    verbose_name = "Enrolled Student"
    verbose_name_plural = "Enrolled Students"


class AdminCourse(admin.ModelAdmin):
    list_display = ['id','title','course_code','department','credits']
    list_filter = ['course_code','department']
    search_fields = ['title','course_code']
    inlines = [EnrolledStudentsInline]




admin.site.register(Department,AdminDepartment)
admin.site.register(Major,AdminMajor)
admin.site.register(StudentProfile,AdminStudentProfile)
admin.site.register(Course,AdminCourse)

