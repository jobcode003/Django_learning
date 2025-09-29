from django.http import HttpResponse
from django.shortcuts import render
from django.contrib.auth import login,authenticate
from .forms import TextPredictionForm

#from form.models import UserData
from django.contrib.auth.models import  User
def send(request):
    if request.method=="POST":
        username=request.POST.get("name")
        email=request.POST.get("email")
        password=request.POST.get("password")
        data=User.objects.create_user(username=username,email=email,password=password)
        #data.save()
        login(request,data)
        return HttpResponse("sign up successful")

    return render(request,"form_proj/index.html")

def get(request):
    if request.method=="POST":
        username=request.POST.get("username")
        password=request.POST.get("password")
        auth=authenticate(request,username=username,password=password)
        if auth is not None:
            login(request,auth)
            return HttpResponse("signed in successfully")
        else:
            return HttpResponse("failed sign in")
    return render(request,"form_proj/login.html")
