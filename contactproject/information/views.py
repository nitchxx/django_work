from django.shortcuts import render
from .forms import LoginForm
from .models import Customer
def greeting(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            cust = Customer()
            cust.name = form.cleaned_data['name']
            cust.email = form.cleaned_data['email']
            cust.number = form.cleaned_data['number']
            cust.save()
            return render(request,'form-data.html',{
              'username' : cust.name   
            })
    else:
        form = LoginForm()
    return render(request,'index.html',{'form':form})