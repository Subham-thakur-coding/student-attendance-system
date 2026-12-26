# Student Attendance Management System

A beginner-friendly **Django web application** for managing student records and daily attendance, with a practical implementation of **AJAX using jQuery and Django**.

The main learning objective of this project is to understand how AJAX communicates with Django views, how Django returns JSON responses containing rendered HTML, and how to update parts of a webpage without reloading the entire page.

## Project Overview

The Student Attendance Management System provides a simple interface to register students, manage student information, record daily attendance, and monitor attendance records.

It is designed as a learning project to practise Django fundamentals, database operations, CRUD functionality, and asynchronous web interactions.

## Key Features

### Student Management
- Register new students.
- View all registered students.
- Edit student information.
- Delete student records.
- Search students by name.
- Validate student name and age.

### Attendance Management
- Mark students as Present or Absent.
- Record attendance by date.
- Update an existing student's attendance for the same date.
- Edit attendance records.
- Delete attendance records.
- Search attendance by student name.
- Filter attendance by date.
- View total, present, and absent records.
- Calculate the present attendance percentage.

### AJAX Implementation — Main Highlight

AJAX is the primary learning feature of this project.

Instead of refreshing the entire page after every supported operation, the application uses jQuery AJAX to communicate with Django views asynchronously.

**How it works:**

1. The user submits a form.
2. jQuery `$.ajax()` sends the request to a Django view.
3. Django validates the submitted data.
4. Django performs the database operation.
5. Django uses `render_to_string()` to generate updated HTML.
6. Django returns the HTML inside a `JsonResponse`.
7. jQuery updates the relevant table using `.html()`.

**Technologies used in this implementation:**

- jQuery `$.ajax()`
- Django `JsonResponse`
- Django `render_to_string()`
- jQuery `.serialize()`
- jQuery `.html()`

This approach helps demonstrate how frontend JavaScript and backend Django communicate in a real application.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| SQLite | Database |
| HTML5 | Page structure |
| CSS3 | Styling |
| Bootstrap 5 | Responsive UI |
| JavaScript | Frontend interactions |
| jQuery | AJAX requests |

## Project Structure

```text
student-attendance/
│
├── attendance/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── student_attendance/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── template/
│   ├── base.html
│   ├── home.html
│   ├── add_student.html
│   ├── edit_student.html
│   ├── student_list.html
│   ├── student_table.html
│   ├── mark_attendance.html
│   ├── edit_attendance.html
│   ├── attendance_list.html
│   └── attendance_table.html
│
├── static/
│   └── js/
│       └── scripts.js
│
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Database Models

### Student

Stores the basic information of each student.

| Field | Description |
|---|---|
| id | Primary key |
| student_name | Student's name |
| student_age | Student's age |

### Attendance

Stores daily attendance records.

| Field | Description |
|---|---|
| id | Primary key |
| student | Foreign key referencing Student |
| date | Attendance date |
| status | Present or Absent |

A unique constraint on the student and date fields prevents duplicate attendance records for the same student on the same day.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/student-attendance-system.git
```

### 2. Open the project directory

```bash
cd student-attendance-system
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply database migrations

```bash
python manage.py migrate
```

### 7. Create an administrator account

```bash
python manage.py createsuperuser
```

### 8. Start the development server

```bash
python manage.py runserver
```

Open the application in your browser:

```text
http://127.0.0.1:8000/
```

## Learning Objectives

This project provides practical experience with:

- Django MVT architecture.
- Django models and relationships.
- CRUD operations.
- Django ORM queries.
- URL routing and views.
- HTML templates and template inheritance.
- Django form handling and validation.
- CSRF protection.
- jQuery and AJAX.
- JSON responses.
- Rendering HTML fragments using `render_to_string()`.
- Updating webpage content dynamically.

## Project Purpose

This project was developed as a practical learning exercise to strengthen my understanding of Django development, database operations, and frontend-backend communication.

The main focus is learning how AJAX can improve user interaction by updating specific parts of a webpage without requiring a complete page reload.

## Future Improvements

- Add user authentication and role-based access.
- Add attendance reports.
- Add monthly attendance summaries.
- Export attendance reports to PDF or Excel.
- Improve the dashboard with charts.
- Add pagination for larger student records.

## Author

**Subham Thakur**

Beginner Python and Django Developer

Interested in Python Full Stack Development, Web Development, and Generative AI.

---

If you find this project useful for learning Django and AJAX, feel free to explore the source code and learn from it.

**Made with Python and Django.**