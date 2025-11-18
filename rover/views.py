from django.shortcuts import render

def home(request):
    return render(request, 'rover/index.html')
