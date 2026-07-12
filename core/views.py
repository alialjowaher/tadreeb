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

class CourseAddView(FormView):
    template_name = "core/course-create.html"
    form_class = CourseCreateForm
    success_url = reverse_lazy("core:courses-list")

    def form_valid(self, form):
        form.save(commit=True)
        return super(CourseAddView, self).form_valid(form)

    def form_invalid(self, form):
        return super(CourseAddView, self).form_invalid(form)

class CourseUpdateView(UpdateView):
    model = Course
    template_name = "core/course-edit.html"
    fields = ["title", "course_code", "credits", "department"]
    context_object_name = "course"
    success_url = reverse_lazy("core:courses-list")

class CourseDeleteView(DeleteView):
    model = Course
    template_name = "core/course-delete.html"
    context_object_name = "course"
    success_url = reverse_lazy("core:courses-list")

class CourseDetailsView(DetailView):
    model = Course
    template_name = "core/course-details.html"
    context_object_name = "course"



class MajorsList(ListView):
    model = Major
    template_name = "core/major-list.html"
    context_object_name = "majors"

class MajorAddView(CreateView):
    model = Major
    template_name = "core/major-add.html"
    fields = "__all__"
    success_url = reverse_lazy("core:majors-list")

class MajorUpdateView(UpdateView):
    model = Major
    template_name = "core/major-edit.html"
    fields = "__all__"
    context_object_name = "major"
    success_url = reverse_lazy("core:majors-list")

class MajorDeleteView(DeleteView):
    model = Major
    template_name = "core/major-delete.html"
    context_object_name = "major"
    success_url = reverse_lazy("core:majors-list")


