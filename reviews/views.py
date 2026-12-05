from django.shortcuts import render
from .models import Publisher

def index(request):
    name="Bernard"
    return render(request, 'base.html',{"name":name})


from django.views.generic import ListView
from .models import Publisher

class PublisherListView(ListView):
    model = Publisher
    template_name = 'publisher_list.html'
    context_object_name = 'publishers'  