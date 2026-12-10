from django.shortcuts import render
from .forms import CustomerAdd
from .models import Customer
def greeting(request):
    if request.method == 'POST':
        form = CustomerAdd(request.POST)
        if form.is_valid():
            cust = form.save()
            return render(request,'index.html',{
                'message': 'Data saved to db'
            })
    else:
        form = CustomerAdd()
    return render(request,'index.html',{'form':form})

def customerlist(request):
    customers = Customer.objects.order_by('name','email')
    return render(request,'allcustomer.html',{'customers':customers})

def customerdata(request):
    customers =  Customer.objects.filter(email__contains='@example.com').values()
    return render(request,'filteredcustomer.html',{'customers':customers})