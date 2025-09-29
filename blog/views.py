from django.http import HttpResponse
from django.shortcuts import  render,redirect
from blog.models import Users

def hello(request):
    return HttpResponse("hello world, this is a function based view")
def say(request):
    if request.method=="POST":
        name=request.POST.get("name")
        age=request.POST.get("age")
        password=request.POST.get("password")
        data=Users(name=name,age=age,password=password)
        data.save()
        return redirect('hello')
    return render(request,"blog/indes.html",)


