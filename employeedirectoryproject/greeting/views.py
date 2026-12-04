from django.shortcuts import render

def greeting(request):
    my_objects = [
        {'name': 'John', 'job_title': 'Devoloper', 'salary': 60000, 'full_time':True},
        {'name': 'Jane', 'job_title': 'Tester', 'salary': 35000, 'full_time':False},
        {'name': 'Bob', 'job_title': 'HR', 'salary': 95000 , 'full_time':True}
    ]
    context = {'my_objects': my_objects}
    return render(request, 'index.html', context)
