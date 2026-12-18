from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('add/', views.student_create, name='student_add'),
    path('students/pdf/', views.all_students_pdf, name='students_pdf'),
    path('results/summary/', views.result_summary_report, name='result_summary_report'),
    path('student/<int:pk>/', views.student_detail, name='student_detail'),
    path('student/<int:pk>/semester-report/', views.semester_subject_report, name='semester_subject_report'),
    path('student/<int:pk>/edit/', views.student_edit, name='student_edit'),
]
