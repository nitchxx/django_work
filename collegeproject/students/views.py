from django.shortcuts import render, redirect

def student_list(request, welcome_message):

    if request.method == 'POST':
        # Process submitted form data here

        return redirect(
            'students:student_list',
            welcome_message='Students'
        )

    students = ['Arun', 'Rahul', 'Anjali', 'Meera', 'Vishnu']

    return render(request, 'students/student_list.html', {
        'students': students,
        'welcome_message': welcome_message
    })