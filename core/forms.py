from django.forms import ModelForm, RadioSelect

from .models import Course, Department


class CourseCreateForm(ModelForm):
    class Meta:
        model = Course
        fields = ['title', 'course_code', 'credits', 'department']
        widgets = {
            "department": RadioSelect(choices=Department.objects.all()),
        }