from django.shortcuts import render
from .forms import MovieSelector
from .models import moviedb
def greeting(request):
    if request.method == 'POST':
        form = MovieSelector(request.POST)
        if form.is_valid():
            mov = moviedb()
            mov.moviename = form.cleaned_data['moviename']
            mov.release_year = form.cleaned_data['release_year']
            mov.save()
            return render(request,'form-data.html',{
                 'movie_name' : mov.moviename,
                 'release_year' : mov.release_year
            })
    else:
        form = MovieSelector()
    return render(request,'index.html',{'form':form})