from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import *

from .models import Course, Major
from .forms import CourseCreateForm


# def home(request):
#     context = {
#         "all_course": Course.objects.all(),
#         "all_majors": Major.objects.all()
#     }
    # return render(request, template_name="core/home.html", context=context)

# View, ListView ,TemplateView,  CreateView, UpdateView, FormView
class Home(TemplateView):
    template_name = "core/home.html"

    def get_context_data(self, **kwargs):
        context = super(Home, self).get_context_data(**kwargs)
        context['all_course'] = Course.objects.all()
        context['all_majors'] = Major.objects.all()
        context['cs_courses'] = Course.cs_courses_titles(self)
        return context



class CoursesList(ListView):
    model = Course
    template_name = "core/course-list.html"
    context_object_name = "courses"


# CreateView FormView
class CourseCreateView(FormView):
    template_name = "core/course-create.html"
    form_class = CourseCreateForm
    success_url = reverse_lazy("core:courses-list")

    def form_valid(self, form):

        form.save(commit=True)
        return super(CourseCreateView, self).form_valid(form)

    def form_invalid(self, form):
        return super(CourseCreateView, self).form_invalid(form)



