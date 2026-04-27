from django.shortcuts import render

def index(request):
    return render(request, 'index.html')

def left_sidebar(request):
    return render(request, 'left-sidebar.html')

def right_sidebar(request):
    return render(request, 'right-sidebar.html')

def no_sidebar(request):
    return render(request, 'no-sidebar.html')
