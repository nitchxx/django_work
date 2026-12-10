from django.shortcuts import render
from .forms import BooksAddForm
def greeting(request):
    if request.method == 'POST':
        form = BooksAddForm(request.POST)
        if form.is_valid():
            book = form.save()
            return render(request,'form-data.html',{
                'message': 'Data saved to db',
                'books': book
                 })
    else:
        form = BooksAddForm()
    return render(request,'index.html',{'form':form})