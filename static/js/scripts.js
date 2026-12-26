$(document).ready(function () {

    // ADD STUDENT
    $('#addStudentForm').submit(function (e) {

        e.preventDefault();

        $.ajax({
            url: $(this).attr('action'),
            method: 'POST',
            data: $(this).serialize(),

            success: function (response) {

                alert(response.message);

                $('#studentTableContainer').html(response.students);

                $('#addStudentForm')[0].reset();
            },

            error: function (xhr) {

                let response = xhr.responseJSON;

                if (response) {
                    alert(response.message);
                } else {
                    alert('Something went wrong.');
                }
            }
        });

    });


    // EDIT STUDENT
    $('#editStudentForm').submit(function (e) {

        e.preventDefault();

        $.ajax({
            url: $(this).attr('action'),
            method: 'POST',
            data: $(this).serialize(),

            success: function (response) {

                alert(response.message);

                window.location.href = '/student-list/';
            },

            error: function (xhr) {

                let response = xhr.responseJSON;

                if (response) {
                    alert(response.message);
                } else {
                    alert('Something went wrong.');
                }
            }
        });

    });


    // DELETE STUDENT
    $(document).on('submit', '.deleteStudentForm', function (e) {

        e.preventDefault();

        let form = $(this);

        if (confirm('Are you sure you want to delete this student?')) {

            $.ajax({
                url: form.attr('action'),
                method: 'POST',
                data: form.serialize(),

                success: function (response) {

                    alert(response.message);

                    $('#studentTableContainer').html(response.students);
                },

                error: function () {
                    alert('Unable to delete student.');
                }
            });

        }

    });


    // MARK ATTENDANCE
    $('#markAttendanceForm').submit(function (e) {

        e.preventDefault();

        $.ajax({
            url: $(this).attr('action'),
            method: 'POST',
            data: $(this).serialize(),

            success: function (response) {

                alert(response.message);

                $('#attendanceTableContainer').html(response.attendances);

                $('#markAttendanceForm')[0].reset();
            },

            error: function (xhr) {

                let response = xhr.responseJSON;

                if (response) {
                    alert(response.message);
                } else {
                    alert('Something went wrong.');
                }
            }
        });

    });


    // EDIT ATTENDANCE
    $('#editAttendanceForm').submit(function (e) {

        e.preventDefault();

        $.ajax({
            url: $(this).attr('action'),
            method: 'POST',
            data: $(this).serialize(),

            success: function (response) {

                alert(response.message);

                window.location.href = '/attendance-list/';
            },

            error: function (xhr) {

                let response = xhr.responseJSON;

                if (response) {
                    alert(response.message);
                } else {
                    alert('Something went wrong.');
                }
            }
        });

    });


    // DELETE ATTENDANCE
    $(document).on('submit', '.deleteAttendanceForm', function (e) {

        e.preventDefault();

        let form = $(this);

        if (confirm('Are you sure you want to delete this attendance?')) {

            $.ajax({
                url: form.attr('action'),
                method: 'POST',
                data: form.serialize(),

                success: function (response) {

                    alert(response.message);

                    $('#attendanceTableContainer').html(response.attendances);
                },

                error: function () {
                    alert('Unable to delete attendance.');
                }
            });

        }

    });

});