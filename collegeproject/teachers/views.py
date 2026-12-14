from django.shortcuts import render

def teacher_list(request, welcome_message):

    teachers = [
        'John',
        'Priya',
        'David',
        'Anu',
        'Robert'
    ]

    return render(request, 'teachers/teacher_list.html', {
        'teachers': teachers,
        'welcome_message': welcome_message
    })