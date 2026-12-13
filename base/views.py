# from django.shortcuts import render
# from django.http import HttpResponse

# # Create your views here.
# def Index():
#     return HttpResponse("Hello, world. You're at the base index.")


from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return HttpResponse("Welcome to my To-Do List!")

#contact_us
#about_us

def contact_us(request):
    return HttpResponse("Contact us page.")

def about_us(request):
    return HttpResponse("About us page.")

def home(request):
    return render(request, 'home.html')