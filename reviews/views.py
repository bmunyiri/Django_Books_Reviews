from django.shortcuts import render

def index(request):
    name="Bernard"
    return render(request, 'base.html',{"name":name})


