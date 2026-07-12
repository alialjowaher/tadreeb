from django.urls import path
from .views import Home, CoursesList, CourseAddView, CourseUpdateView, CourseDeleteView, MajorsList, MajorAddView, \
    MajorUpdateView , MajorDeleteView,CourseDetailsView

app_name = "core"
urlpatterns = [
    path('', Home.as_view(), name='home'),

    path('courses/', CoursesList.as_view(), name='courses-list'),
    path('courses/add/', CourseAddView.as_view(), name='course-add'),
    path('courses/edit/<int:pk>', CourseUpdateView.as_view(), name='course-edit'),
    path('courses/detail/<int:pk>', CourseDetailsView.as_view(), name='course-detail'),
    path('courses/delete/<int:pk>', CourseDeleteView.as_view(), name='course-delete'),

    path('majors/', MajorsList.as_view(), name='majors-list'),
    path('majors/add/', MajorAddView.as_view(), name='major-add'),
    path('majors/edit/<int:pk>', MajorUpdateView.as_view(), name='major-update'),
    path('majors/delete/<int:pk>', MajorDeleteView.as_view(), name='major-delete'),

]
