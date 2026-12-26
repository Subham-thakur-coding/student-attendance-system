from django.shortcuts import render, get_object_or_404, redirect
from django.template.loader import render_to_string
from django.http import JsonResponse
from .models import Student, Attendance


# HOME
def home(request):

    total_students = Student.objects.count()
    total_attendance = Attendance.objects.count()

    return render(request, 'home.html', {
        'total_students': total_students,
        'total_attendance': total_attendance
    })


# ADD STUDENT
def add_student(request):

    if request.method == 'POST':

        student_name = request.POST.get('student_name', '').strip()
        student_age = request.POST.get('student_age', '').strip()

        if not student_name:
            return JsonResponse({
                'success': False,
                'message': 'Student name is required.'
            }, status=400)

        elif not student_age or not student_age.isdigit():
            return JsonResponse({
                'success': False,
                'message': 'Please enter a valid age.'
            }, status=400)

        elif int(student_age) <= 0:
            return JsonResponse({
                'success': False,
                'message': 'Age must be greater than zero.'
            }, status=400)

        Student.objects.create(
            student_name=student_name,
            student_age=int(student_age)
        )

        students = Student.objects.all().order_by('-id')

        student_html = render_to_string(
            'student_table.html',
            {'students': students},
            request=request
        )

        return JsonResponse({
            'success': True,
            'message': 'Student added successfully!',
            'students': student_html
        })

    students = Student.objects.all().order_by('-id')

    return render(request, 'add_student.html', {
        'students': students
    })


# EDIT STUDENT
def edit_student(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':

        student_name = request.POST.get('student_name', '').strip()
        student_age = request.POST.get('student_age', '').strip()

        if not student_name:
            return JsonResponse({
                'success': False,
                'message': 'Student name is required.'
            }, status=400)

        elif not student_age or not student_age.isdigit():
            return JsonResponse({
                'success': False,
                'message': 'Please enter a valid age.'
            }, status=400)

        elif int(student_age) <= 0:
            return JsonResponse({
                'success': False,
                'message': 'Age must be greater than zero.'
            }, status=400)

        student.student_name = student_name
        student.student_age = int(student_age)
        student.save()

        students = Student.objects.all().order_by('-id')

        student_html = render_to_string(
            'student_table.html',
            {'students': students},
            request=request
        )

        return JsonResponse({
            'success': True,
            'message': 'Student updated successfully!',
            'students': student_html
        })

    students = Student.objects.all().order_by('-id')

    return render(request, 'edit_student.html', {
        'student': student,
        'students': students
    })


# STUDENT LIST
def student_list(request):

    search = request.GET.get('search', '').strip()

    students = Student.objects.all().order_by('-id')

    if search:
        students = students.filter(
            student_name__icontains=search
        )

    return render(request, 'student_list.html', {
        'students': students,
        'search': search
    })


# DELETE STUDENT
def delete_student(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':

        student.delete()

        students = Student.objects.all().order_by('-id')

        student_html = render_to_string(
            'student_table.html',
            {'students': students},
            request=request
        )

        return JsonResponse({
            'success': True,
            'message': 'Student deleted successfully!',
            'students': student_html
        })

    return JsonResponse({
        'success': False,
        'message': 'Invalid request method.'
    }, status=405)


# MARK ATTENDANCE
def mark_attendance(request):

    students = Student.objects.all().order_by('student_name')

    if request.method == 'POST':

        student_id = request.POST.get('student')
        date = request.POST.get('date')
        status = request.POST.get('status')

        if not student_id:
            return JsonResponse({
                'success': False,
                'message': 'Please select a student.'
            }, status=400)

        elif not date:
            return JsonResponse({
                'success': False,
                'message': 'Please select a date.'
            }, status=400)

        elif status not in ['Present', 'Absent']:
            return JsonResponse({
                'success': False,
                'message': 'Please select a valid attendance status.'
            }, status=400)

        student = Student.objects.filter(id=student_id).first()

        if student is None:
            return JsonResponse({
                'success': False,
                'message': 'Selected student does not exist.'
            }, status=400)

        # Create or update attendance for this student and date
        Attendance.objects.update_or_create(
            student=student,
            date=date,
            defaults={'status': status}
        )

        attendances = Attendance.objects.all().order_by('-date', '-id')

        attendance_html = render_to_string(
            'attendance_table.html',
            {'attendances': attendances},
            request=request
        )

        return JsonResponse({
            'success': True,
            'message': 'Attendance saved successfully!',
            'attendances': attendance_html
        })

    attendances = Attendance.objects.all().order_by('-date', '-id')

    return render(request, 'mark_attendance.html', {
        'students': students,
        'attendances': attendances
    })


# ATTENDANCE LIST
def attendance_list(request):

    selected_date = request.GET.get('date')
    search = request.GET.get('search', '').strip()

    attendances = Attendance.objects.all().order_by('-date', '-id')

    if selected_date:
        attendances = attendances.filter(date=selected_date)

    if search:
        attendances = attendances.filter(
            student__student_name__icontains=search
        )

    total_present = attendances.filter(status='Present').count()
    total_absent = attendances.filter(status='Absent').count()

    total_attendance = total_present + total_absent

    if total_attendance > 0:
        percentage = (total_present / total_attendance) * 100
    else:
        percentage = 0

    return render(request, 'attendance_list.html', {
        'attendances': attendances,
        'selected_date': selected_date,
        'search': search,
        'total_present': total_present,
        'total_absent': total_absent,
        'total_attendance': total_attendance,
        'percentage': percentage
    })


# EDIT ATTENDANCE
def edit_attendance(request, id):

    attendance = get_object_or_404(Attendance, id=id)

    if request.method == 'POST':

        status = request.POST.get('status')

        if status not in ['Present', 'Absent']:
            return JsonResponse({
                'success': False,
                'message': 'Please select a valid attendance status.'
            }, status=400)

        attendance.status = status
        attendance.save()

        attendances = Attendance.objects.all().order_by('-date', '-id')

        attendance_html = render_to_string(
            'attendance_table.html',
            {'attendances': attendances},
            request=request
        )

        return JsonResponse({
            'success': True,
            'message': 'Attendance updated successfully!',
            'attendances': attendance_html
        })

    return render(request, 'edit_attendance.html', {
        'attendance': attendance
    })


# DELETE ATTENDANCE
def delete_attendance(request, id):

    attendance = get_object_or_404(Attendance, id=id)

    if request.method == 'POST':

        attendance.delete()

        attendances = Attendance.objects.all().order_by('-date', '-id')

        attendance_html = render_to_string(
            'attendance_table.html',
            {'attendances': attendances},
            request=request
        )

        return JsonResponse({
            'success': True,
            'message': 'Attendance deleted successfully!',
            'attendances': attendance_html
        })

    return JsonResponse({
        'success': False,
        'message': 'Invalid request method.'
    }, status=405)