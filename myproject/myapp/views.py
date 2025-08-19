from django.shortcuts import render
from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from .models import *

# Create your views here.
def home(request):
    var=str("Hello Nikita")
    return render (request,'home.html')

def about(request):
    var="Nikita is my love and she is very preety girl in the word"
    # return HttpResponse(var)
    return render (request,'about.html',{'var':var})

def Dilkhush(request):
    var="Dilkhush love Nikita but Dilkhus can't talk with nikita because now they are with toughter"
    return render(request,'Dilkhush.html',{'var':var})

def login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        print(username)
        print(password)
        # Check if user already exists
        # if User.objects.filter(username=username).exists():
        #     messages.error(request, 'Username already taken')
        #     return redirect('register_user')

        # Create new user and save to database
        user = User.objects.create(username=username, password=password)
        user.save()

        messages.success(request, 'User created successfully!')
        # return redirect('register_user')  # You can redirect to login/home if needed

    return render(request, 'login.html')  # Your login.html template
