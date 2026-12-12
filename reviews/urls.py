from django.urls import path
from . import views

urlpatterns = [
    # Notice we use 'PublisherListView.as_view()' instead of 'publisher_list'
    path('publishers/', views.PublisherListView.as_view(), name='publisher_list'),
    path('index/',views.index, name="index"),

]
