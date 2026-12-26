from django.db import models

# Create your models here.
class Student(models.Model):
    student_name = models.CharField(max_length= 100)
    student_age = models.IntegerField()
    
    def __str__(self) -> str:
        return self.student_name
    
class Attendance(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    date = models.DateField()
    status = models.CharField(max_length=10, choices=[
        ('Present', 'Present'),
        ('Absent', 'Absent')
    ])
    
    class Meta:
        constraints=[
            models.UniqueConstraint(
                fields=['student', 'date'],
                name='unique_student_attendance_per_day'
            )
        ]
        
    def __str__(self) -> str:
        return self.student.student_name