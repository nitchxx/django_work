from django.shortcuts import render

def greeting(request):
    my_objects = [
        {'name': 'John', 'grade': 'A', 'pass': True},
        {'name': 'Jane', 'grade': 'C', 'pass': True},
        {'name': 'Bob', 'grade': 'E', 'pass': False}
    ]
    context = {'my_objects': my_objects}
    return render(request, 'index.html', context)