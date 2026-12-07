from django.shortcuts import render
def greeting(request):
    if request.GET:
        username = request.GET.get('userName')
        return render(request,'userpage.html',{
            'username': username
        })
    return render(request,'login.html' )