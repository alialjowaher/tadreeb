from django.core.validators import MinLengthValidator, MinValueValidator, MaxValueValidator
from django.db import models
from django.contrib.auth.models import User


class Department(models.Model):
    name = models.CharField(max_length=100, help_text="e.g., Computer Science")
    code = models.CharField(max_length=10, help_text="e.g., CS")

    def __str__(self):
        return self.name


class Major(models.Model):
    name = models.CharField(max_length=150, help_text="e.g., Software Engineering")
    required_credits = models.PositiveIntegerField(default=120)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='majors')
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True)
    student_id = models.CharField(max_length=20, unique=True)
    major = models.ForeignKey(Major, on_delete=models.SET_NULL, null=True, blank=True, related_name='students')

    def __str__(self):
        return self.user.username


class Course(models.Model):
    title = models.CharField(max_length=200, help_text="e.g., Intro to Python")
    course_code = models.CharField(max_length=20, unique=True, help_text="e.g., CS101")
    credits = models.PositiveIntegerField(default=3)

    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='courses')
    enrolled_students = models.ManyToManyField(StudentProfile, related_name='registered_courses', blank=True)

    def __str__(self):
        return self.title

    def cs_courses_titles(self):
        return Course.objects.filter(department__code__in=['CSM']).values("title")
