from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Todolist


# Index page
def index(request):
    return render(request, 'index.html')


# Contact Us page
def contact_us(request):
    return HttpResponse("Contact us page.")


# About Us page
def about_us(request):
    return HttpResponse("About us page.")


# Home page
def home(request):
    persons = [
        {"name": "John", "age": 30},
        {"name": "Jane", "age": 25},
        {"name": "Bob", "age": 35},
    ]

    context = {
        "name": "Home Page",
        "age": 30,
        "persons": persons
    }

    return render(request, 'home.html', context)


# Display all tasks
def list(request):
    tasks = Todolist.objects.all()

    context = {
        'tasks': tasks
    }

    return render(request, 'task.html', context)


# Create a new task
def create(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        time = request.POST.get('time')
        if title =='' or description == '' or time == '':
           context = {
            'error': 'All fields are required.'
           }
           return render(request, 'create.html', context)

        Todolist.objects.create(
            title=title,
            description=description,
            time=time
        )

        return redirect('/task/')

    return render(request, 'create.html')

def mark(request, pk):
    task = Todolist.objects.get(pk=pk)
    task.is_completed = True
    task.save()
    return redirect('/task/')

def update(request, pk):
    task = Todolist.objects.get(pk=pk)

    if request.method == 'POST':
        task.title = request.POST.get('title')
        task.description = request.POST.get('description')
        task.time = request.POST.get('time')
        task.is_completed = request.POST.get('status') == 'completed'

        task.save()
        return redirect('/task/')

    return render(request, 'update.html', {'task': task})

# Delete a task
def delete(request, pk):
    task = Todolist.objects.get(pk=pk)
    task.delete()
    return redirect('/task/')

def edit(request, pk):
    task = Todolist.objects.get(pk=pk)
    if request.method == 'POST':
        return HttpResponse("This is Edit.")
        task.title = request.POST.get('title')
        task.description = request.POST.get('description')
        task.save()
        return redirect('/task/')
    

        # task.save()
        # return redirect('/task/')
    context = {
        'task': task
    }
    return render(request, 'edit.html', {'task': task}, context)

    # if request.method == 'POST':
    #     task.title = request.POST.get('title')
    #     task.description = request.POST.get('description')
    #     task.time = request.POST.get('time')
    #     task.is_completed = request.POST.get('status') == 'completed'

    #     task.save()
    #     return redirect('/task/')

    # return render(request, 'edit.html', {'task': task})

 




# User Registration
def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
            return redirect('register')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists!")
            return redirect('register')

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(request, "Account created successfully!")
        return redirect('register')

    return render(request, 'register.html')

