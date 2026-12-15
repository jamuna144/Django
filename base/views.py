# from django.shortcuts import render
# from django.http import HttpResponse

# # Create your views here.
# def Index():
#     return HttpResponse("Hello, world. You're at the base index.")


from django.shortcuts import render
from django.http import HttpResponse
from .models import Todolist

# def index(request):
#     return HttpResponse("Welcome to my To-Do List!")

def index(request):
    return render(request, 'index.html')
#contact_us
#about_us

def contact_us(request):
    return HttpResponse("Contact us page.")

def about_us(request):
    return HttpResponse("About us page.")

def home(request):
    persons = [
        {"name": "John", "age": 30},
        {"name": "Jane", "age": 25},
        {"name": "Bob", "age": 35},
        {"name": "Alice", "age": 28},
        {"name": "Charlie", "age": 32},
        {"name": "Eve", "age": 27},
        {"name": "Frank", "age": 40},
        {"name": "Grace", "age": 29},
        {"name": "Hannah", "age": 31},
        {"name": "Ian", "age": 26},
        {"name": "Jack", "age": 33},
    ]
    context = {
        "name":"Home Page",
        "age": 30,
        "persons": persons
    }
    return render(request, 'home.html', context)

def list(request):
    tasks = Todolist.objects.all()
    context = {
        'tasks': tasks
    }
    return render(request, 'task.html', context)