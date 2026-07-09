from django.urls import path
from .views import Home, CoursesList, CourseCreateView

app_name = "core"
urlpatterns = [
    path('', Home.as_view(), name='home'),
    path('courses/', CoursesList.as_view(), name='courses-list'),
    path('courses/add/', CourseCreateView.as_view(), name='course-add'),

]
