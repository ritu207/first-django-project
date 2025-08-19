
from django.shortcuts import render

def home(request):
    return render(request, 'myapp/home.html')

# Create your views here.
def about(request):
    return render(request, 'myapp/about.html')

def contact(request):
    return render(request, 'myapp/contact.html')