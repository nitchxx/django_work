from django.shortcuts import render

def home(request):

    students = ['Arun', 'Rahul', 'Anjali', 'Meera']

    return render(request, 'home.html', {'students': students})


def result(request, student_name):

    results = {
        'Arun': {'English': 85, 'Mathematics': 92, 'Science': 88, 'Computer': 95},
        'Rahul': {'English': 75, 'Mathematics': 80, 'Science': 78, 'Computer': 85},
        'Anjali': {'English': 90, 'Mathematics': 95, 'Science': 92, 'Computer': 98},
        'Meera': {'English': 80, 'Mathematics': 85, 'Science': 89, 'Computer': 90}
    }

    student_result = results.get(student_name)

    return render(request, 'result.html', {
        'student_name': student_name,
        'student_result': student_result
    })