from django.shortcuts import render

# Create your views here.

def index(request):
    return render(request,'index.html')
def Hospital_home(request):
    return render(request,'Hospital/index.html')
def Lab_home(request):
    return render(request,'Lab/index.html')
def Admin_home(request):
    return render(request,'Admin/index.html')
def Doctor_home(request):
    return render(request,'Doctor/index.html')