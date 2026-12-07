from django.shortcuts import render
def greeting(request):
    if request.method == 'POST':
     username = request.POST.get('username')
     favouritecolor = request.POST.get('favouritecolor')
     return render(request,'userpage.html',{
         'formData':request.POST,
         'username': username,
         'favouritecolor' : favouritecolor
     })
    return render(request,'home.html')