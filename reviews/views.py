from django.shortcuts import render
from .models import Publisher

def index(request):
    name="Bernard"
    publishers= Publisher.objects.all()
    context={"publishers":publishers}
    return render(request, 'index.html',context)


from django.views.generic import ListView
from .models import Publisher

class PublisherListView(ListView):
    model = Publisher
    template_name = 'publisher_list.html'
    context_object_name = 'publishers'  
