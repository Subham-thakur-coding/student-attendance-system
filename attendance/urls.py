from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    # Student
    path('add-student/', views.add_student, name='add_student'),
    path('student-list/', views.student_list, name='student_list'),
    path('edit-student/<int:id>/', views.edit_student, name='edit_student'),
    path('delete-student/<int:id>/', views.delete_student, name='delete_student'),

    # Attendance
    path('mark-attendance/', views.mark_attendance, name='mark_attendance'),
    path('attendance-list/', views.attendance_list, name='attendance_list'),
    path('edit-attendance/<int:id>/', views.edit_attendance, name='edit_attendance'),
    path('delete-attendance/<int:id>/', views.delete_attendance, name='delete_attendance'),
]